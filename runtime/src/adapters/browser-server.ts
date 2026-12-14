import { createHash } from 'node:crypto';
import { createServer } from 'node:http';
import { readFile, realpath, stat } from 'node:fs/promises';
import path from 'node:path';
import type { AdapterContext, BrowserRequest, JsonObject } from '../contract.js';
import { ArtworkError } from '../errors.js';
import { relativePath, resolveInside } from '../paths.js';

export interface BrowserOptions {
  selector: string;
  fonts: { css: string; text: string }[];
  packageFiles: Record<string, string>;
}

const object = (value: unknown): value is Record<string, unknown> =>
  value !== null && typeof value === 'object' && !Array.isArray(value);

export function parseBrowserOptions(context: AdapterContext): BrowserOptions {
  const options = context.node.options;
  const invalid = (message: string): never => { throw new ArtworkError('BROWSER_OPTIONS', message, context.node.id); };
  if (typeof options.selector !== 'string' || !options.selector.trim()) invalid('Browser options require a nonempty selector');
  const fonts = options.fonts ?? [];
  if (!Array.isArray(fonts) || !fonts.every(font => object(font) && typeof font.css === 'string' &&
      font.css.trim() && typeof font.text === 'string' && font.text.length > 0)) {
    invalid('fonts must contain { css: nonempty string, text: nonempty string } declarations');
  }
  const packageFiles = options.packageFiles ?? {};
  if (!object(packageFiles) || !Object.values(packageFiles).every(file => typeof file === 'string')) {
    invalid('packageFiles must map relative vendor aliases to node_modules file paths');
  }
  for (const [alias, file] of Object.entries(packageFiles)) {
    relativePath(alias);
    relativePath(file as string);
    if (!(file as string).startsWith('node_modules/')) invalid(`Package file must be inside node_modules/: ${file}`);
  }
  return { selector: options.selector as string, fonts: fonts as BrowserOptions['fonts'],
    packageFiles: packageFiles as Record<string, string> };
}

const mimeTypes: Record<string, string> = {
  '.html': 'text/html; charset=utf-8', '.htm': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8', '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png',
  '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.gif': 'image/gif',
  '.json': 'application/json', '.woff': 'font/woff', '.woff2': 'font/woff2',
  '.ttf': 'font/ttf', '.otf': 'font/otf', '.wasm': 'application/wasm',
};

const urlPath = (relative: string): string => `/${relative.split('/').map(encodeURIComponent).join('/')}`;

export interface ArtworkServer {
  origin: string;
  entryUrl: string;
  request: BrowserRequest;
  packageFiles: JsonObject[];
  close(): Promise<void>;
}

/** A resource is a declared capability, never an arbitrary filesystem URL. */
export async function serveArtwork(context: AdapterContext): Promise<ArtworkServer> {
  const options = parseBrowserOptions(context);
  if (!context.node.sources.includes(context.node.entry)) {
    throw new ArtworkError('BROWSER_OPTIONS', 'Browser entry must be a declared source', context.node.id);
  }
  const resources = new Map<string, { bytes: Buffer; mime: string; checkPath(): Promise<string> }>();
  const mount = async (relative: string, checkPath: () => Promise<string>, mime?: string): Promise<Buffer> => {
    relativePath(relative);
    if (resources.has(relative)) throw new ArtworkError('BROWSER_OPTIONS', `Duplicate resource URL: /${relative}`, context.node.id);
    // Pin the bytes used by this invocation so recorded hashes describe what is served.
    const bytes = await readFile(await checkPath());
    resources.set(relative, { bytes, mime: mime ?? mimeTypes[path.extname(relative).toLowerCase()] ?? 'application/octet-stream', checkPath });
    return bytes;
  };
  for (const source of context.node.sources) {
    await mount(source, () => resolveInside(context.projectRoot, source, true));
  }
  for (const [name, input] of Object.entries(context.request.inputs)) {
    if (!/^[A-Za-z0-9_-]+$/.test(name) || !(name in context.node.inputs)) {
      throw new ArtworkError('BROWSER_OPTIONS', `Undeclared browser input: ${name}`, context.node.id);
    }
    await mount(`inputs/${name}`, async () => {
      // Inputs may be upstream artifacts outside the source snapshot. Only their
      // explicitly resolved paths are authorized; no directory is exposed.
      const file = await realpath(input.path);
      if (!(await stat(file)).isFile()) throw new ArtworkError('INVALID_PATH', `Input is not a regular file: ${name}`, context.node.id);
      return file;
    }, input.mediaType ?? mimeTypes[path.extname(input.path).toLowerCase()]);
  }
  const packages: JsonObject[] = [];
  for (const [alias, file] of Object.entries(options.packageFiles)) {
    const packageRelative = file.slice('node_modules/'.length);
    const checkPath = async (): Promise<string> => {
      await resolveInside(context.dependencyRoot, file, true);
      return resolveInside(path.join(context.dependencyRoot, 'node_modules'), packageRelative, true);
    };
    const bytes = await mount(`vendor/${alias}`, checkPath, mimeTypes[path.extname(file).toLowerCase()] ?? 'application/octet-stream');
    const parts = packageRelative.split('/');
    const packageName = parts[0].startsWith('@') ? parts.slice(0, 2).join('/') : parts[0];
    const manifestRelative = `node_modules/${packageName}/package.json`;
    const manifestFile = await resolveInside(context.dependencyRoot, manifestRelative, true);
    await resolveInside(path.join(context.dependencyRoot, 'node_modules'), `${packageName}/package.json`, true);
    let manifest: unknown;
    try { manifest = JSON.parse(await readFile(manifestFile, 'utf8')); }
    catch (error) { throw new ArtworkError('BROWSER_OPTIONS', `Cannot read ${manifestRelative}: ${(error as Error).message}`, context.node.id); }
    if (!object(manifest) || typeof manifest.version !== 'string' || !manifest.version.trim()) {
      throw new ArtworkError('BROWSER_OPTIONS', `Package requires a version in ${manifestRelative}`, context.node.id);
    }
    packages.push({ alias, path: file, package: packageName, version: manifest.version,
      sha256: createHash('sha256').update(bytes).digest('hex') });
  }

  const server = createServer((request, response) => {
    void (async () => {
      try {
        if (request.method !== 'GET' && request.method !== 'HEAD') { response.writeHead(405); response.end(); return; }
        const rawPath = (request.url ?? '').split('?')[0];
        if (!rawPath.startsWith('/') || rawPath.startsWith('//')) throw new Error('Expected origin-relative URL');
        const decoded = decodeURIComponent(rawPath.slice(1));
        // One decode only. Residual escapes can conceal a second traversal decode.
        if (/%[0-9a-f]{2}/i.test(decoded)) throw new Error('Multiple URL encoding is not allowed');
        relativePath(decoded);
        const resource = resources.get(decoded);
        if (!resource) { response.writeHead(404); response.end('Resource is not declared'); return; }
        await resource.checkPath();
        response.writeHead(200, { 'Content-Type': resource.mime, 'Content-Length': resource.bytes.length,
          'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' });
        response.end(request.method === 'HEAD' ? undefined : resource.bytes);
      } catch (error) {
        response.writeHead(400, { 'Content-Type': 'text/plain; charset=utf-8' });
        response.end(`Invalid resource path: ${(error as Error).message}`);
      }
    })();
  });
  await new Promise<void>((resolve, reject) => {
    const fail = (error: Error): void => { server.off('listening', listening); reject(error); };
    const listening = (): void => { server.off('error', fail); resolve(); };
    server.once('error', fail);
    server.once('listening', listening);
    server.listen(0, '127.0.0.1');
  });
  const address = server.address();
  if (!address || typeof address === 'string') throw new Error('Artwork server has no TCP address');
  const origin = `http://127.0.0.1:${address.port}`;
  const { outputDir: _outputDir, ...request } = context.request;
  const browserRequest: BrowserRequest = { ...request, inputs: Object.fromEntries(
    Object.entries(request.inputs).map(([name, input]) => [name, { ...input, path: `${origin}${urlPath(`inputs/${name}`)}` }]),
  ) };
  return { origin, entryUrl: `${origin}${urlPath(context.node.entry)}`, request: browserRequest, packageFiles: packages,
    close: () => new Promise<void>((resolve, reject) => {
      server.close(error => error ? reject(error) : resolve());
      server.closeAllConnections();
    }) };
}
