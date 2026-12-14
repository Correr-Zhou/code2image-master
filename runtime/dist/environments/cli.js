import path from 'node:path';
import { ArtworkError } from '../errors.js';
import { prepareProfileFile, prepareProject } from './prepare.js';
const help = `Usage: code2image doctor <project> [options]
       code2image prepare <project> [options]
       code2image doctor|prepare <environment.json> --profile <id> [options]
Options: --json --target <export-name> --cache-root <directory> --base-python <path>
  --isolated --allow-large chromium --node <path> --python <path> --browser <path>
  --browser-arg <value> --timeout-ms <positive-number>
doctor checks declared requirements without writing or installing. prepare installs
missing lightweight dependencies privately; Chromium downloads require explicit permission.
--profile selects one standalone profile and cannot be combined with --target.
Exit codes: 0 ready, 1 failed install/probe or I/O, 2 missing/confirmation/usage.
`;
function usage(message) { throw new ArtworkError('CLI_USAGE', message); }
/** CLI interrupts cancel owned work; callers await cleanup before removing handlers. */
export function cliCancellation() {
    const controller = new AbortController();
    const abort = () => controller.abort();
    process.on('SIGINT', abort);
    process.on('SIGTERM', abort);
    return { signal: controller.signal, dispose: () => {
            process.removeListener('SIGINT', abort);
            process.removeListener('SIGTERM', abort);
        } };
}
/** Resolve explicit native selections without turning defaults into overrides. */
export function preparationHost(root, host) {
    const selection = (value) => value !== undefined &&
        (value.includes('/') || value.includes('\\') || value === '.' || value === '..') ? path.resolve(root, value) : value;
    const node = selection(host.node), python = selection(host.python ?? process.env.CODE2IMAGE_PYTHON), browser = selection(host.browser ?? process.env.CODE2IMAGE_BROWSER);
    return { ...host, ...(node === undefined ? {} : { node }), ...(python === undefined ? {} : { python }), ...(browser === undefined ? {} : { browser }) };
}
/** Routine summaries omit dependency inventories and local per-node binding maps. */
export function preparationSummary(result, standalone = false) {
    const binding = result.bindings.standalone;
    return { schemaVersion: 1, scope: result.scope, status: result.status, elapsedMs: result.elapsedMs,
        profiles: result.receipts.map(receipt => ({ profileId: receipt.profileId, id: receipt.id, status: receipt.status,
            source: receipt.source, elapsedMs: receipt.elapsedMs, ...(receipt.logPath ? { logPath: receipt.logPath } : {}),
            ...(receipt.error ? { error: { code: receipt.error.code, message: receipt.error.message.split(/\r?\n/, 1)[0].slice(0, 1000) } } : {}) })),
        actions: result.actions, ...(standalone && binding ? { binding: { host: binding.host, dependencyRoot: binding.dependencyRoot } } : {}) };
}
function emit(output, json) {
    if (json) {
        console.log(JSON.stringify(output));
        return;
    }
    const lines = [`${output.status} (${output.scope ?? 'environment'})`];
    for (const profile of output.profiles ?? []) {
        lines.push(`${profile.profileId}: ${profile.status}; ${profile.source}${profile.logPath ? `; log ${profile.logPath}` : ''}`);
        if (profile.error)
            lines.push(`${profile.error.code}: ${profile.error.message}`);
    }
    if (output.binding)
        lines.push(`Binding: ${JSON.stringify(output.binding)}`);
    for (const action of output.actions ?? [])
        lines.push(`Action: ${JSON.stringify(action)}`);
    if (output.error) {
        const error = output.error;
        lines.push(`${error.code}: ${error.message}`);
    }
    console.log(lines.join('\n'));
}
export async function environmentMain(command, argv) {
    if (argv.length === 1 && ['--help', '-h'].includes(argv[0])) {
        console.log(help);
        return 0;
    }
    const cancellation = cliCancellation();
    try {
        const [root, ...tokens] = argv;
        if (!root || root.startsWith('--'))
            usage('Expected a project directory or standalone environment file');
        const options = { host: {}, checkOnly: command === 'doctor', signal: cancellation.signal };
        let profileId;
        let json = false;
        const seen = new Set();
        for (let index = 0; index < tokens.length; index++) {
            const token = tokens[index], equal = token.indexOf('='), flag = equal < 0 ? token : token.slice(0, equal);
            if (!['--json', '--isolated', '--profile', '--target', '--cache-root', '--base-python', '--allow-large', '--node', '--python', '--browser', '--browser-arg', '--timeout-ms'].includes(flag))
                usage(`Unknown option for ${command}: ${flag}`);
            if (seen.has(flag) && !['--target', '--browser-arg', '--allow-large'].includes(flag))
                usage(`Duplicate option: ${flag}`);
            seen.add(flag);
            if (flag === '--json' || flag === '--isolated') {
                if (equal >= 0)
                    usage(`${flag} does not take a value`);
                if (flag === '--json')
                    json = true;
                else
                    options.isolated = true;
                continue;
            }
            const value = equal >= 0 ? token.slice(equal + 1) : tokens[++index];
            if (!value || equal < 0 && value.startsWith('--'))
                usage(`Expected value for ${flag}; use ${flag}=--flag for values beginning with --`);
            switch (flag) {
                case '--profile':
                    profileId = value;
                    break;
                case '--target':
                    (options.targets ??= []).push(value);
                    break;
                case '--cache-root':
                    options.cacheRoot = path.resolve(value);
                    break;
                case '--base-python':
                    options.basePython = value;
                    break;
                case '--allow-large':
                    if (value !== 'chromium')
                        usage('--allow-large only accepts chromium');
                    (options.allowLarge ??= []).push(value);
                    break;
                case '--node':
                    options.host.node = value;
                    break;
                case '--python':
                    options.host.python = value;
                    break;
                case '--browser':
                    options.host.browser = value;
                    break;
                case '--browser-arg':
                    (options.host.browserArgs ??= []).push(value);
                    break;
                case '--timeout-ms': {
                    const timeout = Number(value);
                    if (!Number.isFinite(timeout) || timeout <= 0)
                        usage('--timeout-ms must be positive and finite');
                    options.host.timeoutMs = timeout;
                    break;
                }
            }
        }
        if (profileId && options.targets)
            usage('--profile cannot be combined with --target');
        const resolved = path.resolve(root);
        options.host = preparationHost(profileId ? path.dirname(resolved) : resolved, options.host);
        const result = profileId ? await prepareProfileFile(resolved, profileId, options) : await prepareProject(resolved, options);
        emit(preparationSummary(result, !!profileId), json);
        return result.status === 'ready' ? 0 : result.status === 'failed' ? 1 : 2;
    }
    catch (error) {
        const structured = { code: error instanceof ArtworkError ? error.code : 'IO_ERROR', message: error.message.split(/\r?\n/, 1)[0].slice(0, 1000) };
        emit({ schemaVersion: 1, status: 'failed', error: structured }, argv.includes('--json'));
        return structured.code === 'IO_ERROR' ? 1 : 2;
    }
    finally {
        cancellation.dispose();
    }
}
