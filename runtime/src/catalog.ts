import { readdir, readFile, stat } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { ArtworkError } from './errors.js';

export interface TechnologyEntry {
  schemaVersion: 1; id: string; name: string; aliases: string[];
  kind: 'language' | 'library' | 'runtime' | 'format' | 'application';
  summary: string; tags: string[]; backends: string[];
  inputs: string[]; outputs: string[]; editable: string[];
  preparation: 'builtin' | 'npm' | 'python' | 'existing-program' | 'custom';
  status: 'candidate' | 'documented' | 'example' | 'verified';
  limitations: string[]; sources: string[];
  reference?: string; evidence: { path: string; scope: string }[];
}
export interface CatalogHit {
  id: string; name: string; summary: string; status: TechnologyEntry['status'];
  preparation: TechnologyEntry['preparation']; reasons: string[];
}

const builtinRoot = fileURLToPath(new URL('../../catalog/', import.meta.url));
const object = (value: unknown): value is Record<string, unknown> => typeof value === 'object' && value !== null && !Array.isArray(value);
const nonempty = (value: unknown): value is string => typeof value === 'string' && value.trim().length > 0 && !value.includes('\0');
function invalid(file: string, message: string): never { throw new ArtworkError('CATALOG_INVALID', `Invalid catalog entry ${file}: ${message}`); }
function strings(value: unknown, file: string, field: string, required = false): string[] {
  if (!Array.isArray(value) || !value.every(nonempty) || required && value.length === 0) invalid(file, `${field} must be ${required ? 'a nonempty' : 'an'} array of nonempty strings`);
  return value;
}
function text(value: unknown, file: string, field: string): string {
  if (!nonempty(value)) invalid(file, `${field} must be a nonempty string`);
  return value;
}
function choice<T extends string>(value: unknown, choices: readonly T[], file: string, field: string): T {
  if (typeof value !== 'string' || !choices.includes(value as T)) invalid(file, `Unknown ${field}`);
  return value as T;
}
function remote(value: string): boolean {
  try { const url = new URL(value); return ['https:', 'http:'].includes(url.protocol) && !!url.hostname; } catch { return false; }
}
function localOrRemote(value: unknown, root: string, file: string, field: string): string {
  const location = text(value, file, field);
  if (remote(location)) return location;
  if (/^[a-z][a-z0-9+.-]*:/i.test(location)) invalid(file, `${field} must be a local path or an HTTP(S) URL`);
  return path.resolve(root, location);
}
function validate(value: unknown, root: string, file: string): TechnologyEntry {
  if (!object(value) || value.schemaVersion !== 1) invalid(file, 'Expected schemaVersion 1 object');
  const id = text(value.id, file, 'id');
  if (!/^[a-zA-Z0-9][a-zA-Z0-9._-]*$/.test(id)) invalid(file, 'id must be a stable identifier without path separators');
  const entry: TechnologyEntry = {
    schemaVersion: 1, id, name: text(value.name, file, 'name'), aliases: strings(value.aliases, file, 'aliases'),
    kind: choice(value.kind, ['language', 'library', 'runtime', 'format', 'application'], file, 'kind'),
    summary: text(value.summary, file, 'summary'), tags: strings(value.tags, file, 'tags'),
    backends: strings(value.backends, file, 'backends', true), inputs: strings(value.inputs, file, 'inputs'),
    outputs: strings(value.outputs, file, 'outputs', true), editable: strings(value.editable, file, 'editable'),
    preparation: choice(value.preparation, ['builtin', 'npm', 'python', 'existing-program', 'custom'], file, 'preparation'),
    status: choice(value.status, ['candidate', 'documented', 'example', 'verified'], file, 'status'),
    limitations: strings(value.limitations, file, 'limitations'), sources: strings(value.sources, file, 'sources', true), evidence: [],
  };
  if (!entry.sources.every(remote)) invalid(file, 'sources must be HTTP(S) URLs');
  if (value.reference !== undefined) entry.reference = localOrRemote(value.reference, root, file, 'reference');
  if (!Array.isArray(value.evidence)) invalid(file, 'evidence must be an array');
  entry.evidence = value.evidence.map(item => {
    if (!object(item)) invalid(file, 'evidence must contain path/scope objects');
    return { path: localOrRemote(item.path, root, file, 'evidence.path'), scope: text(item.scope, file, 'evidence.scope') };
  });
  if (['example', 'verified'].includes(entry.status) && entry.evidence.length === 0) invalid(file, `${entry.status} status requires evidence`);
  if (entry.status === 'documented' && !entry.reference) invalid(file, 'documented status requires a reference');
  if (entry.status === 'candidate' && entry.limitations.length === 0) invalid(file, 'candidate status requires limitations');
  return entry;
}

/** Reads data only; references, evidence and neighboring executable files are never imported or read. */
export async function loadCatalog(extraDirectories: string[] = []): Promise<TechnologyEntry[]> {
  const entries: TechnologyEntry[] = [];
  const ids = new Set<string>();
  for (const directory of [builtinRoot, ...extraDirectories]) {
    const root = path.resolve(directory);
    const technologies = path.join(root, 'technologies');
    const nested = await stat(technologies).catch(error => {
      if ((error as NodeJS.ErrnoException).code === 'ENOENT') return null;
      throw error;
    });
    const dataDirectory = nested?.isDirectory() ? technologies : root;
    const files = (await readdir(dataDirectory, { withFileTypes: true })).filter(file => file.isFile() && file.name.endsWith('.json')).map(file => file.name).sort();
    for (const filename of files) {
      const file = path.join(dataDirectory, filename);
      const content = await readFile(file, 'utf8');
      let value: unknown;
      try { value = JSON.parse(content); } catch { invalid(file, 'Malformed JSON'); }
      const entry = validate(value, root, file);
      if (ids.has(entry.id)) throw new ArtworkError('CATALOG_DUPLICATE', `Duplicate catalog ID: ${entry.id}`);
      ids.add(entry.id); entries.push(entry);
    }
  }
  return entries.sort((a, b) => compareIds(a.id, b.id));
}

function compareIds(a: string, b: string): number { return a < b ? -1 : a > b ? 1 : 0; }
function normalize(value: string): string { return value.normalize('NFKC').toLowerCase().trim(); }

/** Deterministic metadata matching; short hits deliberately omit references and execution evidence. */
export function searchCatalog(entries: TechnologyEntry[], query: string, limit = 5): CatalogHit[] {
  if (!Number.isInteger(limit) || limit < 1 || limit > 50) throw new ArtworkError('CLI_USAGE', 'Catalog limit must be an integer from 1 to 50');
  const needle = normalize(query);
  const matches = entries.map(entry => {
    const reasons: string[] = [];
    let score = 0;
    const match = (field: string, values: string[], exact: number, partial: number): void => {
      for (const value of values) {
        const normalized = normalize(value);
        if (!normalized.includes(needle)) continue;
        score = Math.max(score, normalized === needle ? exact : partial);
        reasons.push(`${field}${normalized === needle ? ' exact' : ''}: ${value}`);
      }
    };
    if (needle) {
      match('id', [entry.id], 1000, 700); match('name', [entry.name], 900, 600); match('alias', entry.aliases, 800, 500);
      match('tag', entry.tags, 400, 400); match('summary', [entry.summary], 300, 300);
    } else { score = 1; reasons.push('Listed technology'); }
    const hit: CatalogHit = { id: entry.id, name: entry.name, summary: entry.summary, status: entry.status, preparation: entry.preparation, reasons };
    return { score, hit };
  });
  return matches.filter(match => match.score > 0).sort((a, b) => b.score - a.score || compareIds(a.hit.id, b.hit.id)).slice(0, limit).map(match => match.hit);
}
