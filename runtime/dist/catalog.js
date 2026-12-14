import { readdir, readFile, stat } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { ArtworkError } from './errors.js';
const builtinRoot = fileURLToPath(new URL('../../catalog/', import.meta.url));
const object = (value) => typeof value === 'object' && value !== null && !Array.isArray(value);
const nonempty = (value) => typeof value === 'string' && value.trim().length > 0 && !value.includes('\0');
function invalid(file, message) { throw new ArtworkError('CATALOG_INVALID', `Invalid catalog entry ${file}: ${message}`); }
function strings(value, file, field, required = false) {
    if (!Array.isArray(value) || !value.every(nonempty) || required && value.length === 0)
        invalid(file, `${field} must be ${required ? 'a nonempty' : 'an'} array of nonempty strings`);
    return value;
}
function text(value, file, field) {
    if (!nonempty(value))
        invalid(file, `${field} must be a nonempty string`);
    return value;
}
function choice(value, choices, file, field) {
    if (typeof value !== 'string' || !choices.includes(value))
        invalid(file, `Unknown ${field}`);
    return value;
}
function remote(value) {
    try {
        const url = new URL(value);
        return ['https:', 'http:'].includes(url.protocol) && !!url.hostname;
    }
    catch {
        return false;
    }
}
function localOrRemote(value, root, file, field) {
    const location = text(value, file, field);
    if (remote(location))
        return location;
    if (/^[a-z][a-z0-9+.-]*:/i.test(location))
        invalid(file, `${field} must be a local path or an HTTP(S) URL`);
    return path.resolve(root, location);
}
function validate(value, root, file) {
    if (!object(value) || value.schemaVersion !== 1)
        invalid(file, 'Expected schemaVersion 1 object');
    const id = text(value.id, file, 'id');
    if (!/^[a-zA-Z0-9][a-zA-Z0-9._-]*$/.test(id))
        invalid(file, 'id must be a stable identifier without path separators');
    const entry = {
        schemaVersion: 1, id, name: text(value.name, file, 'name'), aliases: strings(value.aliases, file, 'aliases'),
        kind: choice(value.kind, ['language', 'library', 'runtime', 'format', 'application'], file, 'kind'),
        summary: text(value.summary, file, 'summary'), tags: strings(value.tags, file, 'tags'),
        backends: strings(value.backends, file, 'backends', true), inputs: strings(value.inputs, file, 'inputs'),
        outputs: strings(value.outputs, file, 'outputs', true), editable: strings(value.editable, file, 'editable'),
        preparation: choice(value.preparation, ['builtin', 'npm', 'python', 'existing-program', 'custom'], file, 'preparation'),
        status: choice(value.status, ['candidate', 'documented', 'example', 'verified'], file, 'status'),
        limitations: strings(value.limitations, file, 'limitations'), sources: strings(value.sources, file, 'sources', true), evidence: [],
    };
    if (!entry.sources.every(remote))
        invalid(file, 'sources must be HTTP(S) URLs');
    if (value.reference !== undefined)
        entry.reference = localOrRemote(value.reference, root, file, 'reference');
    if (!Array.isArray(value.evidence))
        invalid(file, 'evidence must be an array');
    entry.evidence = value.evidence.map(item => {
        if (!object(item))
            invalid(file, 'evidence must contain path/scope objects');
        return { path: localOrRemote(item.path, root, file, 'evidence.path'), scope: text(item.scope, file, 'evidence.scope') };
    });
    if (['example', 'verified'].includes(entry.status) && entry.evidence.length === 0)
        invalid(file, `${entry.status} status requires evidence`);
    if (entry.status === 'documented' && !entry.reference)
        invalid(file, 'documented status requires a reference');
    if (entry.status === 'candidate' && entry.limitations.length === 0)
        invalid(file, 'candidate status requires limitations');
    return entry;
}
/** Reads data only; references, evidence and neighboring executable files are never imported or read. */
export async function loadCatalog(extraDirectories = []) {
    const entries = [];
    const ids = new Set();
    for (const directory of [builtinRoot, ...extraDirectories]) {
        const root = path.resolve(directory);
        const technologies = path.join(root, 'technologies');
        const nested = await stat(technologies).catch(error => {
            if (error.code === 'ENOENT')
                return null;
            throw error;
        });
        const dataDirectory = nested?.isDirectory() ? technologies : root;
        const files = (await readdir(dataDirectory, { withFileTypes: true })).filter(file => file.isFile() && file.name.endsWith('.json')).map(file => file.name).sort();
        for (const filename of files) {
            const file = path.join(dataDirectory, filename);
            const content = await readFile(file, 'utf8');
            let value;
            try {
                value = JSON.parse(content);
            }
            catch {
                invalid(file, 'Malformed JSON');
            }
            const entry = validate(value, root, file);
            if (ids.has(entry.id))
                throw new ArtworkError('CATALOG_DUPLICATE', `Duplicate catalog ID: ${entry.id}`);
            ids.add(entry.id);
            entries.push(entry);
        }
    }
    return entries.sort((a, b) => compareIds(a.id, b.id));
}
function compareIds(a, b) { return a < b ? -1 : a > b ? 1 : 0; }
function normalize(value) { return value.normalize('NFKC').toLowerCase().trim(); }
/** Deterministic metadata matching; short hits deliberately omit references and execution evidence. */
export function searchCatalog(entries, query, limit = 5) {
    if (!Number.isInteger(limit) || limit < 1 || limit > 50)
        throw new ArtworkError('CLI_USAGE', 'Catalog limit must be an integer from 1 to 50');
    const needle = normalize(query);
    const matches = entries.map(entry => {
        const reasons = [];
        let score = 0;
        const match = (field, values, exact, partial) => {
            for (const value of values) {
                const normalized = normalize(value);
                if (!normalized.includes(needle))
                    continue;
                score = Math.max(score, normalized === needle ? exact : partial);
                reasons.push(`${field}${normalized === needle ? ' exact' : ''}: ${value}`);
            }
        };
        if (needle) {
            match('id', [entry.id], 1000, 700);
            match('name', [entry.name], 900, 600);
            match('alias', entry.aliases, 800, 500);
            match('tag', entry.tags, 400, 400);
            match('summary', [entry.summary], 300, 300);
        }
        else {
            score = 1;
            reasons.push('Listed technology');
        }
        const hit = { id: entry.id, name: entry.name, summary: entry.summary, status: entry.status, preparation: entry.preparation, reasons };
        return { score, hit };
    });
    return matches.filter(match => match.score > 0).sort((a, b) => b.score - a.score || compareIds(a.hit.id, b.hit.id)).slice(0, limit).map(match => match.hit);
}
