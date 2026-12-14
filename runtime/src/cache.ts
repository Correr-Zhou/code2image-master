import { createHash, randomUUID } from 'node:crypto';
import { lstat, mkdir, mkdtemp, readFile, rename, rm, writeFile } from 'node:fs/promises';
import path from 'node:path';
import type { Canvas, EnvironmentInfo, Json, JsonObject, NodeSpec, WorkerResponse } from './contract.js';
import { inspectArtifacts } from './artifacts.js';
import { resolveInside } from './paths.js';

const cacheVersion = 1;
const hash = (bytes: Uint8Array | string): string => createHash('sha256').update(bytes).digest('hex');

/** Contract-validated JSON only; object order is immaterial, array order is not. */
export function stableJson(value: Json): string {
  if (Array.isArray(value)) return `[${value.map(stableJson).join(',')}]`;
  if (value !== null && typeof value === 'object') {
    return `{${Object.keys(value).sort().map(key => `${JSON.stringify(key)}:${stableJson(value[key])}`).join(',')}}`;
  }
  return JSON.stringify(value);
}

export function cacheKey(args: { node: NodeSpec; canvas: Canvas; params: JsonObject;
  sourceHashes: Record<string, string>; inputHashes: Record<string, string>; environment: EnvironmentInfo }): string {
  const { node, canvas, sourceHashes, inputHashes, environment } = args;
  const params = Object.fromEntries(node.paramKeys.map(key => [key, args.params[key]]));
  return hash(stableJson({ cacheVersion, protocolVersion: 1, node: node as unknown as Json,
    canvas: canvas as unknown as Json, params, sourceHashes, inputHashes,
    environment: { backend: environment.backend, adapterVersion: environment.adapterVersion, fingerprint: environment.fingerprint } }));
}

function entryDirectory(cacheDir: string, key: string): string {
  if (!/^[a-f0-9]{64}$/.test(key)) throw new Error('Expected a SHA-256 cache key');
  return path.join(cacheDir, key);
}
interface CacheEntry { cacheVersion: number; response: WorkerResponse; hashes: Record<string, string> }

/** Cache files are copied into private run files, never hardlinked to mutable outputs. */
export async function restoreCachedNode(cacheDir: string, key: string, outputDir: string, node: NodeSpec): Promise<WorkerResponse | null> {
  const entryDir = entryDirectory(cacheDir, key);
  const created: string[] = [];
  try {
    // A cache entry must itself be a directory, not a link to external storage.
    if (!(await lstat(entryDir)).isDirectory()) throw new Error('Invalid cache entry directory');
    const entry = JSON.parse(await readFile(await resolveInside(entryDir, 'entry.json', true), 'utf8')) as CacheEntry;
    if (entry?.cacheVersion !== cacheVersion || !entry.hashes || typeof entry.hashes !== 'object' || Array.isArray(entry.hashes)) throw new Error('Invalid cache manifest');
    const cachedOutput = path.join(entryDir, 'output');
    if (!(await lstat(cachedOutput)).isDirectory()) throw new Error('Invalid cached output directory');
    const inspection = await inspectArtifacts(node, cachedOutput, entry.response);
    const names = Object.keys(node.outputs);
    if (inspection.checks.some(check => check.status === 'fail') || Object.keys(entry.hashes).length !== names.length ||
      names.some(name => !Object.hasOwn(entry.hashes, name) || !/^[a-f0-9]{64}$/.test(entry.hashes[name]) || inspection.artifacts[name]?.sha256 !== entry.hashes[name])) {
      throw new Error('Cache artifact checks or hashes failed');
    }
    for (const artifact of Object.values(inspection.artifacts)) {
      const target = await resolveInside(outputDir, artifact.path, false);
      if (created.includes(target)) continue;
      await mkdir(path.dirname(target), { recursive: true });
      const bytes = await readFile(artifact.absolutePath);
      await writeFile(target, bytes, { flag: 'wx' });
      created.push(target);
    }
    // Verify the bytes in the current run too, including copy-time changes.
    const restored = await inspectArtifacts(node, outputDir, entry.response);
    if (restored.checks.some(check => check.status === 'fail') || names.some(name => restored.artifacts[name]?.sha256 !== entry.hashes[name])) {
      throw new Error('Restored artifact checks or hashes failed');
    }
    return entry.response;
  } catch {
    for (const file of created) await rm(file, { force: true }).catch(() => {});
    // A missing entry stays a miss. Existing corrupt or incomplete entries are
    // isolated so a successful rerender can atomically publish a fresh one.
    await rename(entryDir, path.join(cacheDir, `.bad-${key}-${randomUUID()}`)).catch(() => {});
    return null;
  }
}

/** Publish only a complete private copy, with the manifest and all content hashes. */
export async function storeCachedNode(cacheDir: string, key: string, outputDir: string, response: WorkerResponse): Promise<void> {
  const entryDir = entryDirectory(cacheDir, key);
  await mkdir(cacheDir, { recursive: true });
  const temporary = await mkdtemp(path.join(cacheDir, '.tmp-'));
  try {
    const saved = JSON.parse(JSON.stringify(response)) as WorkerResponse;
    const hashes: Record<string, string> = Object.create(null);
    const cachedOutput = path.join(temporary, 'output');
    await mkdir(cachedOutput);
    for (const [name, artifact] of Object.entries(saved.artifacts)) {
      const source = await resolveInside(outputDir, artifact.path, true);
      const target = await resolveInside(cachedOutput, artifact.path, false);
      await mkdir(path.dirname(target), { recursive: true });
      const bytes = await readFile(source);
      // Distinct named outputs may deliberately refer to the same native file.
      try { await writeFile(target, bytes, { flag: 'wx' }); }
      catch (error) { if ((error as NodeJS.ErrnoException).code !== 'EEXIST') throw error; }
      hashes[name] = hash(await readFile(target));
    }
    await writeFile(path.join(temporary, 'entry.json'), stableJson({ cacheVersion,
      response: saved as unknown as Json, hashes }), { flag: 'wx' });
    try { await rename(temporary, entryDir); }
    catch (error) {
      // A complete existing entry wins; never replace its files in place.
      if (!['EEXIST', 'ENOTEMPTY'].includes((error as NodeJS.ErrnoException).code ?? '')) throw error;
    }
  } finally { await rm(temporary, { recursive: true, force: true }); }
}
