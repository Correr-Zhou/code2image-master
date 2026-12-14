import { realpath } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { ArtworkError } from './errors.js';
import { loadStyleCatalog, searchStyles } from './styles.js';
import { readGuidance } from './guidance.js';
const help = `Usage: code2image styles search [query] [--tool <technology-id>] [--limit N] [--json]
       code2image styles show <style-id> [--json]
Search reads metadata only; defaults to 5 hits; limit is 1..50.
Show includes the selected card and techniques as text; methods remain optional references.
Tool filtering lists registered routes and their primary/support roles, not all possible capabilities.
`;
function usage(message) { throw new ArtworkError('CLI_USAGE', message); }
function parse(argv) {
    const [command, ...tokens] = argv;
    if (command !== 'search' && command !== 'show')
        usage('Expected styles search or show');
    let query = '', tool, limit = 5, json = false, positional = false;
    const seen = new Set();
    for (let i = 0; i < tokens.length; i++) {
        const token = tokens[i];
        if (!token.startsWith('--')) {
            if (positional)
                usage(`Unexpected argument: ${token}`);
            query = token;
            positional = true;
            continue;
        }
        const equal = token.indexOf('='), flag = equal < 0 ? token : token.slice(0, equal);
        if (!['--json', ...(command === 'search' ? ['--tool', '--limit'] : [])].includes(flag))
            usage(`Unknown styles option: ${flag}`);
        if (seen.has(flag))
            usage(`Duplicate option: ${flag}`);
        seen.add(flag);
        if (flag === '--json') {
            if (equal >= 0)
                usage('--json does not take a value');
            json = true;
            continue;
        }
        const value = equal < 0 ? tokens[++i] : token.slice(equal + 1);
        if (!value || equal < 0 && value.startsWith('--'))
            usage(`Expected value for ${flag}`);
        if (flag === '--tool')
            tool = value;
        else {
            if (!/^\d+$/.test(value) || Number(value) < 1 || Number(value) > 50)
                usage('--limit must be an integer from 1 to 50');
            limit = Number(value);
        }
    }
    if (command === 'show' && !query.trim())
        usage('styles show requires an ID');
    return { command, query, tool, limit, json };
}
export async function stylesMain(argv) {
    if (argv.length === 1 && ['--help', '-h'].includes(argv[0])) {
        console.log(help);
        return 0;
    }
    try {
        const args = parse(argv), entries = await loadStyleCatalog();
        if (args.command === 'search') {
            const hits = searchStyles(entries, args.query, args);
            const notice = !hits.length ? (args.tool ? 'No registered matching route; capability is not ruled out.' :
                'No matching metadata. Try a shorter medium/style name or list styles; absence does not rule out a drawing capability.') : null;
            console.log(args.json ? JSON.stringify({ schemaVersion: 1, status: 'success', count: hits.length, hits, notice }) :
                [`${hits.length} style hit${hits.length === 1 ? '' : 's'}`, ...hits.map(h => `${h.id}: ${h.name} [${h.status}] — ${h.summary}\n  ${h.reasons.join('; ')}\n  ${h.routes.map(r => `${r.id} [${r.status}]: ${r.tools.map(t => `${t.id} (${t.role})`).join(', ')}`).join('; ')}`), ...(notice ? [notice] : [])].join('\n'));
        }
        else {
            const entry = entries.find(e => e.id === args.query);
            if (!entry)
                throw new ArtworkError('STYLE_NOT_FOUND', `Unknown style ID: ${args.query}`);
            const [card, techniques] = await Promise.all([readGuidance(entry.references.card), readGuidance(entry.references.techniques)]);
            const guidance = { card, techniques };
            console.log(args.json ? JSON.stringify({ schemaVersion: 1, status: 'success', entry, guidance }) :
                [`${entry.id}: ${entry.name} [${entry.status}]`, entry.summary, `Aliases: ${entry.aliases.join(', ')}`,
                    ...Object.entries(entry.tags).map(([key, values]) => `${key}: ${values.join(', ')}`),
                    ...(entry.references.card ? [`Card: ${entry.references.card}`] : []), ...(entry.references.techniques ? [`Techniques: ${entry.references.techniques}`] : []),
                    ...entry.references.components.map(p => `Component: ${p}`),
                    ...entry.routes.map(r => `Route: ${r.id} [${r.status}]; ${r.tools.map(t => `${t.id} (${t.role}): ${t.purpose}`).join('; ')}`),
                    ...entry.evidence.map(e => `Evidence: ${e.path} (${e.scope})`), ...entry.limitations.map(l => `Limitation: ${l}`),
                    ...[card, techniques].filter(g => g !== null).map(g => `\n${g.path} [${g.status}]\n${g.text ?? 'No local guide available; explore the requested style freely.'}`)].join('\n'));
        }
        return 0;
    }
    catch (e) {
        const error = { code: e instanceof ArtworkError ? e.code : 'IO_ERROR', message: String(e.message).split(/\r?\n/, 1)[0].slice(0, 1000) };
        console.log(argv.includes('--json') ? JSON.stringify({ schemaVersion: 1, status: 'failed', error }) : `${error.code}: ${error.message}`);
        return error.code === 'IO_ERROR' ? 1 : 2;
    }
}
if (process.argv[1]) {
    const entry = await realpath(process.argv[1]).catch(() => null);
    if (entry !== null && entry === await realpath(fileURLToPath(import.meta.url)))
        process.exitCode = await stylesMain(process.argv.slice(2));
}
