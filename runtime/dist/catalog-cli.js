#!/usr/bin/env node
import { realpath } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { loadCatalog, searchCatalog } from './catalog.js';
import { ArtworkError } from './errors.js';
import { readGuidance } from './guidance.js';
const help = `Usage: code2image catalog search [query] [--limit N] [--catalog dir] [--json]
       code2image catalog show <id> [--catalog dir] [--json]
Search defaults to at most 5 short hits; limit is 1..50. Repeat --catalog to append data directories.
Search reads metadata only; show includes a selected local reference as text. Neither executes code or installs dependencies.
`;
function usage(message) { throw new ArtworkError('CLI_USAGE', message); }
function parse(argv) {
    const [command, ...tokens] = argv;
    if (command !== 'search' && command !== 'show')
        usage('Expected catalog search or show');
    const args = { command, query: '', limit: 5, directories: [], json: false };
    const seen = new Set();
    let positional = false;
    for (let index = 0; index < tokens.length; index++) {
        const token = tokens[index];
        if (!token.startsWith('--')) {
            if (positional)
                usage(`Unexpected argument: ${token}`);
            args.query = token;
            positional = true;
            continue;
        }
        const equal = token.indexOf('=');
        const flag = equal < 0 ? token : token.slice(0, equal);
        if (!['--catalog', '--json', ...(command === 'search' ? ['--limit'] : [])].includes(flag))
            usage(`Unknown catalog option: ${flag}`);
        if (seen.has(flag) && flag !== '--catalog')
            usage(`Duplicate option: ${flag}`);
        seen.add(flag);
        if (flag === '--json') {
            if (equal >= 0)
                usage('--json does not take a value');
            args.json = true;
            continue;
        }
        const value = equal < 0 ? tokens[++index] : token.slice(equal + 1);
        if (!value || equal < 0 && value.startsWith('--'))
            usage(`Expected value for ${flag}`);
        if (flag === '--catalog')
            args.directories.push(value);
        else {
            if (!/^\d+$/.test(value) || Number(value) < 1 || Number(value) > 50)
                usage('--limit must be an integer from 1 to 50');
            args.limit = Number(value);
        }
    }
    if (command === 'show' && !args.query.trim())
        usage('catalog show requires an ID');
    return args;
}
function showText(entry) {
    return [`${entry.id}: ${entry.name} [${entry.status}; ${entry.preparation}]`, entry.summary,
        `Kind: ${entry.kind}; backends: ${entry.backends.join(', ')}`, `Aliases: ${entry.aliases.join(', ')}`,
        `Tags: ${entry.tags.join(', ')}`, `Inputs: ${entry.inputs.join(', ')}`, `Outputs: ${entry.outputs.join(', ')}`,
        `Editable: ${entry.editable.join(', ')}`, ...entry.limitations.map(item => `Limitation: ${item}`),
        ...entry.sources.map(item => `Source: ${item}`), ...(entry.reference ? [`Reference: ${entry.reference}`] : []),
        ...entry.evidence.map(item => `Evidence: ${item.path} (${item.scope})`)].join('\n');
}
/** Returns an exit code; imports remain inert, and stdout is one JSON object or a short text summary. */
export async function catalogMain(argv) {
    if (argv.length === 1 && ['--help', '-h'].includes(argv[0])) {
        console.log(help);
        return 0;
    }
    try {
        const args = parse(argv);
        const entries = await loadCatalog(args.directories);
        if (args.command === 'search') {
            const hits = searchCatalog(entries, args.query, args.limit);
            console.log(args.json ? JSON.stringify({ schemaVersion: 1, status: 'success', count: hits.length, hits }) :
                [`${hits.length} catalog hit${hits.length === 1 ? '' : 's'}`, ...hits.map(hit => `${hit.id}: ${hit.name} [${hit.status}; ${hit.preparation}] — ${hit.summary}\n  ${hit.reasons.join('; ')}`)].join('\n'));
        }
        else {
            const entry = entries.find(item => item.id === args.query);
            if (!entry)
                throw new ArtworkError('CATALOG_NOT_FOUND', `Unknown catalog ID: ${args.query}`);
            const guidance = await readGuidance(entry.reference);
            console.log(args.json ? JSON.stringify({ schemaVersion: 1, status: 'success', entry, guidance }) :
                showText(entry) + (guidance ? `\n\nUsage reference [${guidance.status}]\n${guidance.text ?? guidance.path}` : ''));
        }
        return 0;
    }
    catch (error) {
        const structured = { code: error instanceof ArtworkError ? error.code : 'IO_ERROR', message: String(error.message).split(/\r?\n/, 1)[0].slice(0, 1000) };
        console.log(argv.includes('--json') ? JSON.stringify({ schemaVersion: 1, status: 'failed', error: structured }) : `${structured.code}: ${structured.message}`);
        return structured.code === 'IO_ERROR' ? 1 : 2;
    }
}
if (process.argv[1]) {
    const entry = await realpath(process.argv[1]).catch(() => null);
    if (entry !== null && entry === await realpath(fileURLToPath(import.meta.url)))
        process.exitCode = await catalogMain(process.argv.slice(2));
}
