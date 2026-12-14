import { readdir, readFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { ArtworkError } from './errors.js';

export type StyleStatus = 'suggested' | 'documented' | 'example' | 'verified';
export interface StyleEvidence { path: string; scope: string }
export interface StyleRoute {
  id: string; tools: { id: string; role: 'primary' | 'support'; purpose: string }[];
  status: StyleStatus; evidence: StyleEvidence[]; limitations: string[];
}
export interface StyleEntry {
  schemaVersion: 1; id: string; name: string; aliases: string[]; summary: string;
  tags: Record<string, string[]>; status: StyleStatus;
  references: { card?: string; techniques?: string; components: string[] };
  routes: StyleRoute[]; evidence: StyleEvidence[]; limitations: string[];
}
export interface StyleHit {
  id: string; name: string; summary: string; status: StyleStatus; reasons: string[];
  routes: { id: string; status: StyleStatus; tools: { id: string; role: 'primary' | 'support' }[] }[];
}
export interface StyleSearchOptions { tool?: string; limit?: number }
const statuses = ['suggested', 'documented', 'example', 'verified'] as const;
const builtinRoot = fileURLToPath(new URL('../../catalog/', import.meta.url));
const object = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null && !Array.isArray(v);
function invalid(file: string, message: string): never { throw new ArtworkError('STYLE_INVALID', `Invalid style ${file}: ${message}`); }
function text(v: unknown, file: string, field: string): string {
  if (typeof v !== 'string' || !v.trim() || v.includes('\0')) invalid(file, `${field} must be nonempty text`);
  return v;
}
function strings(v: unknown, file: string, field: string): string[] {
  if (!Array.isArray(v)) invalid(file, `${field} must be an array`);
  return v.map(item => text(item, file, field));
}
function id(v: unknown, file: string, field: string): string {
  const value = text(v, file, field);
  if (!/^[a-zA-Z0-9][a-zA-Z0-9._-]*$/.test(value)) invalid(file, `${field} must be a stable ID`);
  return value;
}
function status(v: unknown, file: string): StyleStatus {
  if (typeof v !== 'string' || !statuses.includes(v as StyleStatus)) invalid(file, 'Unknown status');
  return v as StyleStatus;
}
function location(v: unknown, root: string, file: string): string {
  const value = text(v, file, 'reference path');
  if (/^[a-z][a-z0-9+.-]*:/i.test(value)) invalid(file, 'References must be local paths');
  return path.resolve(root, value);
}
function evidence(v: unknown, root: string, file: string, declaredStatus: StyleStatus): StyleEvidence[] {
  if (!Array.isArray(v)) invalid(file, 'evidence must be an array');
  if (['example', 'verified'].includes(declaredStatus) && !v.length) invalid(file, `${declaredStatus} requires evidence`);
  return v.map(item => {
    if (!object(item)) invalid(file, 'evidence must contain path/scope objects');
    return { path: location(item.path, root, file), scope: text(item.scope, file, 'evidence.scope') };
  });
}
function limitations(v: unknown, file: string, declaredStatus: StyleStatus): string[] {
  const values = strings(v, file, 'limitations');
  if (declaredStatus === 'suggested' && !values.length) invalid(file, 'Suggested routes require notes on when to use them');
  return values;
}
function validate(v: unknown, root: string, file: string): StyleEntry {
  if (!object(v) || v.schemaVersion !== 1) invalid(file, 'Expected schemaVersion 1 object');
  if (!object(v.tags)) invalid(file, 'tags must be an object');
  if (!object(v.references)) invalid(file, 'references must be an object');
  const declaredStatus = status(v.status, file);
  const refs: StyleEntry['references'] = { components: strings(v.references.components, file, 'components').map(p => location(p, root, file)) };
  if (v.references.card !== undefined) refs.card = location(v.references.card, root, file);
  if (v.references.techniques !== undefined) refs.techniques = location(v.references.techniques, root, file);
  if (declaredStatus !== 'suggested' && !refs.card) invalid(file, `${declaredStatus} requires a card`);
  if (!Array.isArray(v.routes)) invalid(file, 'routes must be an array');
  const routeIds = new Set<string>();
  const routes: StyleRoute[] = v.routes.map(item => {
    if (!object(item) || !Array.isArray(item.tools)) invalid(file, 'routes require objects with tools arrays');
    const routeId = id(item.id, file, 'route.id');
    if (routeIds.has(routeId)) invalid(file, `Duplicate route ID ${routeId}`);
    routeIds.add(routeId);
    const toolIds = new Set<string>();
    const tools: StyleRoute['tools'] = item.tools.map(tool => {
      if (!object(tool) || !['primary', 'support'].includes(tool.role as string)) invalid(file, 'Tool role must be primary or support');
      const toolId = id(tool.id, file, 'tool.id');
      if (toolIds.has(toolId)) invalid(file, `Duplicate tool ID ${toolId}`);
      toolIds.add(toolId);
      return { id: toolId, role: tool.role as 'primary' | 'support', purpose: text(tool.purpose, file, 'tool.purpose') };
    });
    if (!tools.some(t => t.role === 'primary')) invalid(file, 'Route requires a primary tool');
    const routeStatus = status(item.status, file);
    return { id: routeId, tools, status: routeStatus, evidence: evidence(item.evidence, root, file, routeStatus), limitations: limitations(item.limitations, file, routeStatus) };
  });
  if (declaredStatus === 'verified' && !routes.some(r => r.status === 'verified')) invalid(file, 'Verified style requires a verified route');
  return { schemaVersion: 1, id: id(v.id, file, 'id'), name: text(v.name, file, 'name'), aliases: strings(v.aliases, file, 'aliases'),
    summary: text(v.summary, file, 'summary'), tags: Object.fromEntries(Object.entries(v.tags).map(([key, values]) => [text(key, file, 'tag dimension'), strings(values, file, `tags.${key}`)])),
    status: declaredStatus, references: refs, routes, evidence: evidence(v.evidence, root, file, declaredStatus), limitations: limitations(v.limitations, file, declaredStatus) };
}

/** Reads JSON metadata only; referenced documents, images and executable components remain unopened. */
export async function loadStyleCatalog(root = builtinRoot): Promise<StyleEntry[]> {
  root = path.resolve(root); const directory = path.join(root, 'styles');
  const files = (await readdir(directory, { withFileTypes: true })).filter(f => f.isFile() && f.name.endsWith('.json')).map(f => f.name).sort();
  const entries: StyleEntry[] = [], ids = new Set<string>();
  for (const name of files) {
    const file = path.join(directory, name); const content = await readFile(file, 'utf8'); let value: unknown;
    try { value = JSON.parse(content); } catch { invalid(file, 'Malformed JSON'); }
    const entry = validate(value, root, file);
    if (ids.has(entry.id)) invalid(file, `Duplicate style ID ${entry.id}`);
    ids.add(entry.id); entries.push(entry);
  }
  return entries.sort((a, b) => a.id < b.id ? -1 : a.id > b.id ? 1 : 0);
}

/** Matching is deterministic and independent of a renderer, environment or component import. */
export function searchStyles(entries: StyleEntry[], query: string, options: StyleSearchOptions = {}): StyleHit[] {
  const limit = options.limit ?? 5;
  if (!Number.isInteger(limit) || limit < 1 || limit > 50) throw new ArtworkError('CLI_USAGE', 'Style limit must be an integer from 1 to 50');
  const normalize = (v: string) => v.normalize('NFKC').toLowerCase().replace(/[-_\s]+/g, ' ').trim();
  const needle = normalize(query);
  return entries.map(entry => {
    const routes = options.tool === undefined ? entry.routes : entry.routes.filter(r => r.tools.some(t => t.id === options.tool));
    let score = 0; const reasons: string[] = [];
    const match = (field: string, values: string[], exact: number, partial: number) => {
      for (const value of values) { const normalized = normalize(value); if (!normalized.includes(needle)) continue;
        score = Math.max(score, normalized === needle ? exact : partial); reasons.push(`${field}${normalized === needle ? ' exact' : ''}: ${value}`); }
    };
    if (!needle) { score = 1; reasons.push('Listed style'); }
    else { match('id', [entry.id], 1000, 700); match('name', [entry.name], 900, 600); match('alias', entry.aliases, 800, 500);
      for (const [dimension, tags] of Object.entries(entry.tags)) match(`tag.${dimension}`, tags, 400, 400);
      match('summary', [entry.summary], 300, 300); }
    if (!score && needle.includes(' ')) {
      const searchable = normalize([entry.id, entry.name, ...entry.aliases, entry.summary, ...Object.values(entry.tags).flat()].join(' '));
      if (needle.split(' ').every(word => searchable.includes(word))) {
        score = 200; reasons.push(`Combined query terms: ${query}`);
      }
    }
    if (options.tool !== undefined) { if (!routes.length) score = 0; else reasons.push(`Registered tool: ${options.tool}`); }
    const hit: StyleHit = { id: entry.id, name: entry.name, summary: entry.summary, status: entry.status, reasons,
      routes: routes.map(r => ({ id: r.id, status: r.status, tools: r.tools.map(t => ({ id: t.id, role: t.role })) })) };
    const routeRank = options.tool === undefined ? 0 :
      routes.reduce((rank, route) => Math.max(rank, statuses.indexOf(route.status)), 0);
    return { score, routeRank, hit };
  }).filter(v => v.score > 0).sort((a, b) =>
    b.score - a.score || b.routeRank - a.routeRank || (a.hit.id < b.hit.id ? -1 : a.hit.id > b.hit.id ? 1 : 0)
  ).slice(0, limit).map(v => v.hit);
}
