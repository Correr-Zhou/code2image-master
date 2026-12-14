import { createHash } from 'node:crypto';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import path from 'node:path';
import type { Json, LoadedProject } from './contract.js';
import { environmentDependencyFiles } from './environments/manifest.js';
import { ArtworkError } from './errors.js';
import { resolveInside } from './paths.js';

/** Stable JSON preserves prototype-like keys as own properties. */
export function normalizedJson(value: unknown): string {
  const normalize = (item: unknown): Json => {
    if (Array.isArray(item)) return item.map(normalize);
    if (item !== null && typeof item === 'object') return Object.fromEntries(Object.entries(item).sort(([a], [b]) => a < b ? -1 : a > b ? 1 : 0).map(([key, v]) => [key, normalize(v)]));
    return item as Json;
  };
  return `${JSON.stringify(normalize(value), null, 2)}\n`;
}

/** The portable source boundary excludes any machine link appended after capture. */
export function declaredProjectFiles(project: LoadedProject): string[] {
  const files = new Set(['project.json', project.manifest.paramsFile, ...project.manifest.dependencies]);
  if (project.manifest.environmentFile !== undefined) files.add(project.manifest.environmentFile);
  if (project.environment) for (const file of environmentDependencyFiles(project.environment)) files.add(file);
  for (const node of project.manifest.nodes) {
    for (const source of node.sources) files.add(source);
    for (const input of Object.values(node.inputs)) if ('file' in input) files.add(input.file);
  }
  return [...files].sort();
}

/** Hash the actual captured bytes, including the saved manifest and parameters. */
export async function sourceDigest(project: LoadedProject): Promise<string> {
  const digest = createHash('sha256');
  for (const relative of declaredProjectFiles(project)) {
    const bytes = await readFile(await resolveInside(project.root, relative, true));
    digest.update(normalizedJson({ path: relative, sha256: createHash('sha256').update(bytes).digest('hex') }));
  }
  return digest.digest('hex');
}

/** Machine dependency links are excluded; declared source/input bytes must stay captured. */
export async function assertSourceIntegrity(project: LoadedProject, expected: string): Promise<void> {
  try {
    if (await sourceDigest(project) === expected) return;
  } catch (error) {
    throw new ArtworkError('SOURCE_INTEGRITY', `Cannot verify captured source/input files: ${(error as Error).message}`);
  }
  throw new ArtworkError('SOURCE_INTEGRITY', 'Worker changed captured source or declared input files');
}

/** Copies only declared project data. Prepared machine dependencies stay external. */
export async function snapshotProject(project: LoadedProject, runDir: string): Promise<{ project: LoadedProject; sourceDigest: string }> {
  const root = path.join(runDir, 'snapshot');
  await mkdir(root, { recursive: true });
  const digest = createHash('sha256');
  for (const relative of declaredProjectFiles(project)) {
    const bytes = relative === 'project.json' ? Buffer.from(normalizedJson(project.manifest)) :
      relative === project.manifest.paramsFile ? Buffer.from(normalizedJson(project.params)) :
        relative === project.manifest.environmentFile && project.environment ? Buffer.from(normalizedJson(project.environment)) :
        await readFile(await resolveInside(project.root, relative, true));
    const target = await resolveInside(root, relative, false);
    await mkdir(path.dirname(target), { recursive: true });
    await writeFile(target, bytes, { flag: 'wx' });
    digest.update(normalizedJson({ path: relative, sha256: createHash('sha256').update(bytes).digest('hex') }));
  }
  const manifest = JSON.parse(normalizedJson(project.manifest)) as LoadedProject['manifest'];
  const params = JSON.parse(normalizedJson(project.params)) as LoadedProject['params'];
  const environment = project.environment === undefined ? undefined : JSON.parse(normalizedJson(project.environment)) as LoadedProject['environment'];
  const byId = new Map(manifest.nodes.map(node => [node.id, node]));
  return { project: { root, manifest, params, order: project.order.map(node => byId.get(node.id)!), ...(environment ? { environment } : {}) }, sourceDigest: digest.digest('hex') };
}
