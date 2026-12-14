import { createHash } from 'node:crypto';
import { lstat, mkdir, mkdtemp, readFile, readdir, rename, rm, rmdir, writeFile } from 'node:fs/promises';
import path from 'node:path';
import type { Json, LoadedProject, ProducedArtifact, RunResult } from './contract.js';
import { inspectArtifacts } from './artifacts.js';
import { ArtworkError } from './errors.js';
import { resolveInside } from './paths.js';
import { loadProject } from './project.js';
import { readLatest, readRun } from './records.js';
import { declaredProjectFiles, normalizedJson, sourceDigest } from './snapshot.js';

const sha256 = (bytes: Uint8Array): string => createHash('sha256').update(bytes).digest('hex');

/** Latest's artifact checks alone cannot attest that captured source stayed intact. */
export async function successfulSnapshot(root: string, runId?: string): Promise<{ result: RunResult; project: LoadedProject }> {
  const result = runId === undefined ? await readLatest(root) : await readRun(root, runId);
  if (!result) throw new ArtworkError('NO_SUCCESSFUL_RUN', 'Render all exports successfully before checking or exporting this artwork');
  const project = await loadProject(path.join(result.runDir, 'snapshot'));
  if (await sourceDigest(project) !== result.record.sourceDigest) throw new ArtworkError('INVALID_RUN_RECORD', 'Successful snapshot source digest no longer matches its run');
  return { result, project };
}

function portableLayout(files: string[]): void {
  for (const file of files) {
    if (file.split('/').some(part => ['node_modules', '.venv', 'venv', '__pycache__', '.cache', '.git', 'generated'].includes(part)) || file.endsWith('.pyc')) {
      throw new ArtworkError('BUNDLE_LAYOUT', `Cannot export dependency trees or caches as portable declarations: ${file}`);
    }
    if (['exports', 'records', 'RERUN.md'].some(reserved => file === reserved || file.startsWith(`${reserved}/`))) {
      throw new ArtworkError('BUNDLE_LAYOUT', `Declared source conflicts with bundle layout: ${file}`);
    }
  }
}

async function availableDestination(destination: string): Promise<boolean> {
  try {
    const info = await lstat(destination);
    if (!info.isDirectory() || info.isSymbolicLink() || (await readdir(destination)).length) {
      throw new ArtworkError('DESTINATION_EXISTS', `Destination must be a new or empty directory: ${destination}`);
    }
    return true;
  } catch (error) {
    if ((error as NodeJS.ErrnoException).code === 'ENOENT') return false;
    throw error;
  }
}

/** Keep paths as provenance only, never as instructions or future execution state. */
function portableEvidence(value: unknown): Json {
  if (Array.isArray(value)) return value.map(portableEvidence);
  if (value !== null && typeof value === 'object') return Object.fromEntries(Object.entries(value)
    .filter(([key]) => key !== 'executable').map(([key, item]) => [key, portableEvidence(item)]));
  if (typeof value === 'string') {
    if (path.isAbsolute(value) || /^[A-Za-z]:[\\/]/.test(value) || /^(?:file:|https?:\/\/(?:127\.0\.0\.1|localhost)(?::|\/))/.test(value)) return '[original machine path or local URL omitted]';
    return value.replace(/=\/(?:[^\s]*)/g, '=[original machine path omitted]');
  }
  return value as Json;
}

function rerunText(result: RunResult, project: LoadedProject): string {
  const backends = new Set(project.order.map(node => node.backend));
  const external = [...backends].filter(id => !['node', 'python', 'browser'].includes(id));
  const adapterFlags = external.map(id => ` --adapter ${id}=/new/location/${id}-adapter.mjs`).join('');
  const adapterInstructions = external.length ? `\nExternal adapter prerequisites: provide matching ESM modules for ${external.map(id => `\`${id}\``).join(', ')} and inspect their code/dependencies. Register them at the new location with ${external.map(id => `\`--adapter ${id}=/new/location/${id}-adapter.mjs\``).join(', ')}. Project-relative adapter sources are included only when explicitly listed in node sources or dependencies; use their new bundle-relative paths if present. External tool modules are not automatically copied. Recorded old absolute module paths are provenance only and must never be executed automatically.\n` : '';
  return `# Rerun this artwork\n\nThis bundle contains the source snapshot for successful run ${result.record.runId}.\nRuntime source SHA-256: ${result.record.runtime.sourceHash}.${adapterInstructions}\n\n1. Use Node.js 22+. Use the matching **Code2Image Master runtime** from the sender, with its source and lockfile. In that runtime directory run \`npm ci\` and \`npm run build\`. The sourceHash identifies the executing source or dist tree; a rebuild may change that tree identity. Retain the matching runtime/build for provenance, and inspect the new run record when rerunning.\n2. In this artwork directory, ${project.manifest.dependencies.includes('package-lock.json') ? 'run `npm ci` to prepare its declared Node dependencies. ' : 'prepare any dependencies from the included declaration files. '}${backends.has('python') ? 'Use a separate Python 3.10+ environment and prepare the versions recorded in the Python dependency declarations. ' : ''}The bundle excludes dependency installations, caches and machine links.\n3. ${backends.has('browser') ? 'Set `CODE2IMAGE_BROWSER` to a compatible prepared Chromium executable. ' : ''}${backends.has('python') ? 'Set `CODE2IMAGE_PYTHON` or pass `--python` to select the new Python environment. ' : ''}Use \`--node\`, \`--browser\`, \`--browser-arg=--flag\` or \`--timeout-ms\` as needed. Original executable paths in records are provenance only; do not execute them automatically.\n4. From this bundle directory run \`node /path/to/prepared/runtime/dist/cli.js inspect .\`.\n5. Run \`node /path/to/prepared/runtime/dist/cli.js render .${adapterFlags}\` (cache defaults off).\n6. Run \`node /path/to/prepared/runtime/dist/cli.js check .\`.\n\nThe runtime package declares a code2image bin; if you deliberately link that prepared local runtime, the equivalent commands are \`code2image inspect .\`, \`code2image render .\`, and \`code2image check .\`.\n\nexports/ retains the original mapped outputs, including native SVG/JSON/etc. A new run writes generated/; records/run.json is a source-bundle handoff record, not a generated run or latest pointer. Its checks and environment observations describe the original run. PNG/SVG bytes and declared dimensions were rechecked before export. Font glyph coverage, semantic content and artistic quality are not attested. SVG or HTML may embed raster images; native retention does not promise all-vector editing. Compatible reruns do not promise pixel identity across operating systems, fonts, browsers or graphics drivers.\n`;
}

export async function exportBundle(root: string, destination: string, options?: { runId?: string }): Promise<{ destination: string; files: string[]; runId: string }> {
  destination = path.resolve(destination);
  await availableDestination(destination);
  const { result, project } = await successfulSnapshot(root, options?.runId);
  const declared = declaredProjectFiles(project);
  portableLayout(declared);
  await mkdir(path.dirname(destination), { recursive: true });
  const temporary = await mkdtemp(path.join(path.dirname(destination), `.${path.basename(destination)}.tmp-`));
  const hashes: Record<string, string> = Object.create(null);
  const outputs: Record<string, ProducedArtifact & { sha256: string; width?: number; height?: number; node: string; output: string }> = Object.create(null);
  const put = async (relative: string, bytes: Uint8Array): Promise<void> => {
    const target = await resolveInside(temporary, relative, false);
    await mkdir(path.dirname(target), { recursive: true });
    await writeFile(target, bytes, { flag: 'wx' });
    hashes[relative] = sha256(bytes);
  };
  try {
    for (const file of declared) await put(file, await readFile(await resolveInside(project.root, file, true)));
    const nodes = new Map(result.record.nodes.map(node => [node.id, node]));
    for (const [name, ref] of Object.entries(project.manifest.exports)) {
      const artifact = nodes.get(ref.node)!.artifacts[ref.output];
      const bytes = await readFile(await resolveInside(result.runDir, result.record.exports[name], true));
      if (sha256(bytes) !== artifact.sha256) throw new ArtworkError('INVALID_RUN_RECORD', `Output changed during export: ${name}`);
      const relative = `exports/${name}`;
      await put(relative, bytes);
      outputs[name] = { ...artifact, path: relative, node: ref.node, output: ref.output };
    }
    const portableRecord = {
      schemaVersion: 1, kind: 'code2image-source-bundle', status: 'success', runId: result.record.runId,
      runtime: result.record.runtime, sourceDigest: result.record.sourceDigest, elapsedMs: result.record.elapsedMs,
      sourceFiles: Object.fromEntries(declared.map(file => [file, { sha256: hashes[file] }])), exports: outputs,
      nodes: result.record.nodes.map(node => ({ id: node.id, status: node.status, elapsedMs: node.elapsedMs,
        params: node.params, environment: { backend: node.environment.backend, adapterVersion: node.environment.adapterVersion,
          fingerprint: node.environment.fingerprint, cacheEligible: node.environment.cacheEligible,
          ...(node.environment.cacheReason ? { cacheReason: node.environment.cacheReason } : {}),
          provenance: { originalExecutable: node.runtimeEvidence.executable ?? node.environment.evidence.executable ?? null },
          evidence: portableEvidence(node.environment.evidence) }, runtimeEvidence: portableEvidence(node.runtimeEvidence) })),
      checks: portableEvidence(result.record.checks),
    };
    await put('records/run.json', Buffer.from(normalizedJson(portableRecord)));
    await put('RERUN.md', Buffer.from(rerunText(result, project)));
    // Validate assembled bytes and declarations, not only that copy operations succeeded.
    const assembled = await loadProject(temporary);
    if (await sourceDigest(assembled) !== result.record.sourceDigest) throw new ArtworkError('INVALID_RUN_RECORD', 'Source changed while assembling portable snapshot');
    for (const [file, expected] of Object.entries(hashes)) {
      const target = await resolveInside(temporary, file, true);
      if (!(await lstat(target)).isFile() || sha256(await readFile(target)) !== expected) throw new ArtworkError('BUNDLE_CHECK_FAILED', `Bundle file content mismatch: ${file}`);
    }
    for (const [name, ref] of Object.entries(assembled.manifest.exports)) {
      const spec = assembled.manifest.nodes.find(node => node.id === ref.node)!;
      const inspection = await inspectArtifacts({ ...spec, outputs: { [ref.output]: spec.outputs[ref.output] } }, temporary,
        { protocolVersion: 1, artifacts: { [ref.output]: outputs[name] }, diagnostics: [] });
      if (inspection.checks.some(check => check.status === 'fail')) throw new ArtworkError('BUNDLE_CHECK_FAILED', `Copied output failed inspection: ${name}`);
    }
    if (await availableDestination(destination)) await rmdir(destination); // fails safely if it became nonempty
    await rename(temporary, destination);
    return { destination, files: Object.keys(hashes).sort(), runId: result.record.runId };
  } finally { await rm(temporary, { recursive: true, force: true }); }
}
