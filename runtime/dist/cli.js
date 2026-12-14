#!/usr/bin/env node
import { realpath } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createBrowserAdapter } from './adapters/browser.js';
import { createNodeAdapter } from './adapters/node.js';
import { createPythonAdapter } from './adapters/python.js';
import { createExternalAdapter } from './adapters/external.js';
import { BackendRegistry } from './adapters/registry.js';
import { inspectArtifacts } from './artifacts.js';
import { workbenchMain } from './workbench/cli.js';
import { catalogMain } from './catalog-cli.js';
import { stylesMain } from './styles-cli.js';
import { cliCancellation, environmentMain, preparationHost, preparationSummary } from './environments/cli.js';
import { prepareProject } from './environments/prepare.js';
import { ArtworkError } from './errors.js';
import { orderNodes } from './graph.js';
import { exportBundle, successfulSnapshot } from './export.js';
import { loadProject } from './project.js';
import { renderProject } from './runner.js';
const help = `Usage: code2image <command> [arguments] [options]

  catalog search [query] [--limit N] [--catalog dir] [--json]
  catalog show <id> [--catalog dir] [--json]
  styles search [query] [--tool <technology-id>] [--limit N] [--json]
  styles show <style-id> [--json]
  inspect <project> [--json]
  doctor <project> [preparation options] [--json]
  prepare <project> [preparation options] [--json]
  doctor|prepare <environment.json> --profile <id> [preparation options] [--json]
  render <project> [--target <export-name>] [--cache] [--node <path>]
    [--python <path>] [--browser <path>] [--browser-arg <value>]
    [--timeout-ms <positive-number>] [--adapter <backend-id>=<ESM-file>] [preparation options] [--json]
  check <project> [--json]
  export <project> --to <new-directory> [--json]

Preparation options: --cache-root <dir> --base-python <path> --isolated --allow-large chromium.
doctor/prepare also accept render's runtime, target and timeout options.
doctor is read-only; render prepares declared environments before workers start.
Catalog search reads data only and defaults to at most 5 hits; --limit accepts 1..50.
Use --browser-arg=--flag for browser values beginning with --; repeat for multiple arguments.
Render cache defaults off. Python/browser are required only by selected nodes.
Repeat --adapter for distinct custom IDs; relative module paths use the artwork root.
Only selected modules execute, in child hosts with retained logs; built-ins cannot be overridden.
CODE2IMAGE_PYTHON and CODE2IMAGE_BROWSER select prepared environments.
--help displays this help. Exit codes: 0 success/ready, 1 run/check/install/probe failure,
2 usage/contract/precondition error or missing/needs-confirmation preparation.
`;
function usage(message) { throw new ArtworkError('CLI_USAGE', message); }
function parse(argv) {
    const [command, root, ...tokens] = argv;
    if (!['inspect', 'render', 'check', 'export'].includes(command))
        usage('Expected inspect, render, check or export');
    if (!root || root.startsWith('--'))
        usage('Expected a project directory');
    const parsed = { command, root: path.resolve(root), json: false, cache: false, host: {} };
    const seen = new Set();
    for (let index = 0; index < tokens.length; index++) {
        const token = tokens[index];
        const equal = token.indexOf('=');
        const flag = equal < 0 ? token : token.slice(0, equal);
        if (!flag.startsWith('--'))
            usage(`Unexpected argument: ${token}`);
        const allowed = flag === '--json' || command === 'render' && ['--cache', '--target', '--node', '--python', '--browser', '--browser-arg', '--timeout-ms', '--cache-root', '--base-python', '--isolated', '--allow-large', '--adapter'].includes(flag) || command === 'export' && flag === '--to';
        if (!allowed)
            usage(`Unknown option for ${command}: ${flag}`);
        if (seen.has(flag) && !['--target', '--browser-arg', '--allow-large', '--adapter'].includes(flag))
            usage(`Duplicate option: ${flag}`);
        seen.add(flag);
        if (flag === '--json' || flag === '--cache' || flag === '--isolated') {
            if (equal >= 0)
                usage(`${flag} does not take a value`);
            if (flag === '--json')
                parsed.json = true;
            else if (flag === '--cache')
                parsed.cache = true;
            else
                parsed.isolated = true;
            continue;
        }
        const value = equal >= 0 ? token.slice(equal + 1) : tokens[++index];
        if (!value || equal < 0 && value.startsWith('--'))
            usage(`Expected value for ${flag}; use ${flag}=--flag for values beginning with --`);
        switch (flag) {
            case '--adapter': {
                const separator = value.indexOf('=');
                const id = value.slice(0, separator), file = value.slice(separator + 1);
                if (separator < 1 || !/^[A-Za-z0-9_-]+$/.test(id) || !file.trim())
                    usage('--adapter requires <backend-id>=<ESM-file>');
                if (['node', 'python', 'browser'].includes(id))
                    usage(`Cannot override built-in backend with --adapter: ${id}`);
                if (parsed.adapters?.has(id))
                    usage(`Duplicate adapter backend ID: ${id}`);
                (parsed.adapters ??= new Map()).set(id, path.resolve(parsed.root, file));
                break;
            }
            case '--target':
                (parsed.targets ??= []).push(value);
                break;
            case '--cache-root':
                parsed.cacheRoot = path.resolve(value);
                break;
            case '--base-python':
                parsed.basePython = value;
                break;
            case '--allow-large':
                if (value !== 'chromium')
                    usage('--allow-large only accepts chromium');
                (parsed.allowLarge ??= []).push(value);
                break;
            case '--to':
                parsed.destination = value;
                break;
            case '--node':
                parsed.host.node = value;
                break;
            case '--python':
                parsed.host.python = value;
                break;
            case '--browser':
                parsed.host.browser = value;
                break;
            case '--browser-arg':
                (parsed.host.browserArgs ??= []).push(value);
                break;
            case '--timeout-ms': {
                const timeout = Number(value);
                if (!Number.isFinite(timeout) || timeout <= 0)
                    usage('--timeout-ms must be positive and finite');
                parsed.host.timeoutMs = timeout;
                break;
            }
        }
    }
    if (command === 'export' && !parsed.destination)
        usage('export requires --to <new-directory>');
    return parsed;
}
function summary(result) {
    const nodes = new Map(result.record.nodes.map(node => [node.id, node]));
    const artifacts = Object.fromEntries(Object.entries(result.record.exports).map(([name, relative]) => {
        const artifact = [...nodes.values()].flatMap(node => Object.values(node.artifacts)).find(item => item.path === relative);
        return [name, { path: path.join(result.runDir, relative), mediaType: artifact.mediaType, sha256: artifact.sha256,
                ...(artifact.width === undefined ? {} : { width: artifact.width }), ...(artifact.height === undefined ? {} : { height: artifact.height }) }];
    }));
    return { schemaVersion: 1, status: result.record.status, runId: result.record.runId, artifacts,
        nodes: result.record.nodes.map(node => ({ id: node.id, status: node.status, logPath: path.join(result.runDir, node.logPath) })),
        recordPath: path.join(result.runDir, 'record.json'), ...(result.record.error ? { error: { ...result.record.error, message: conciseMessage(result.record.error.message) } } : {}) };
}
function conciseMessage(message) { return message.split(/\r?\n/, 1)[0].slice(0, 1000); }
function emit(output, json) {
    if (json) {
        console.log(JSON.stringify(output));
        return;
    }
    const lines = [`${output.status}${output.runId ? ` run ${output.runId}` : ''}`];
    if (output.error) {
        const error = output.error;
        lines.push(`${error.code}: ${error.message}`);
    }
    if (output.preparation) {
        const preparation = output.preparation;
        lines.push(`Preparation: ${preparation.status} (declared-requirements)`);
        for (const profile of preparation.profiles) {
            lines.push(`${profile.profileId}: ${profile.status}; ${profile.source}${profile.logPath ? `; log ${profile.logPath}` : ''}`);
            if (profile.error)
                lines.push(`${profile.error.code}: ${profile.error.message}`);
        }
        for (const action of preparation.actions)
            lines.push(`Action: ${JSON.stringify(action)}`);
    }
    if (output.backends)
        lines.push(`Backends: ${output.backends.join(', ') || 'none'}`);
    if (output.nodes)
        for (const node of output.nodes) {
            lines.push(`${node.id}: ${node.status ?? node.backend}${node.status === 'failed' ? `; log ${node.logPath}` : ''}`);
            for (const [name, input] of Object.entries(node.inputs ?? {}))
                lines.push(`  ${name} <- ${'file' in input ? input.file : `${input.node}/${input.output}`}`);
        }
    if (output.artifacts)
        for (const [name, artifact] of Object.entries(output.artifacts))
            lines.push(`${name}: ${artifact.path}`);
    if (output.recordPath)
        lines.push(`Record: ${output.recordPath}`);
    if (output.destination)
        lines.push(`Bundle: ${output.destination}; ${output.files.length} files`);
    if (output.checks) {
        const checks = output.checks;
        lines.push(`Checks: ${checks.filter(c => c.status === 'pass').length} pass, ${checks.filter(c => c.status === 'fail').length} fail, ${checks.filter(c => c.status === 'not-measured').length} not measured; loading evidence belongs to the saved run`);
    }
    if (output.exports)
        lines.push(`Exports: ${output.exports.join(', ')}`);
    console.log(lines.join('\n'));
}
/** Returns the process exit code; importing this module never launches commands. */
export async function main(argv) {
    if (argv[0] === 'workbench')
        return workbenchMain(argv.slice(1));
    if (argv[0] === 'catalog')
        return catalogMain(argv.slice(1));
    if (argv[0] === 'styles')
        return stylesMain(argv.slice(1));
    if (argv[0] === 'doctor' || argv[0] === 'prepare')
        return environmentMain(argv[0], argv.slice(1));
    const json = argv.includes('--json');
    if (argv.length === 1 && ['--help', '-h'].includes(argv[0])) {
        console.log(help);
        return 0;
    }
    let command = argv[0];
    const cancellation = command === 'render' ? cliCancellation() : undefined;
    try {
        const args = parse(argv);
        command = args.command;
        if (command === 'inspect') {
            const project = await loadProject(args.root);
            emit({ schemaVersion: 1, status: 'success', backends: [...new Set(project.order.map(node => node.backend))],
                nodes: project.manifest.nodes.map(node => ({ id: node.id, backend: node.backend, entry: node.entry, inputs: node.inputs, outputs: node.outputs })),
                exports: Object.keys(project.manifest.exports), dependencies: project.manifest.dependencies }, args.json);
        }
        else if (command === 'render') {
            const registry = new BackendRegistry();
            registry.register(createNodeAdapter());
            registry.register(createPythonAdapter());
            registry.register(createBrowserAdapter());
            const project = await loadProject(args.root);
            for (const id of new Set(orderNodes(project.manifest, args.targets).map(node => node.backend))) {
                const module = args.adapters?.get(id);
                if (module)
                    registry.register(createExternalAdapter(id, module));
            }
            const options = { host: preparationHost(project.root, args.host), targets: args.targets,
                cacheRoot: args.cacheRoot, basePython: args.basePython, isolated: args.isolated, allowLarge: args.allowLarge, signal: cancellation.signal };
            const preparation = project.environment ? await prepareProject(args.root, options) : undefined;
            if (preparation && preparation.status !== 'ready') {
                emit({ schemaVersion: 1, status: preparation.status, preparation: preparationSummary(preparation) }, args.json);
                return preparation.status === 'failed' ? 1 : 2;
            }
            const result = await renderProject(args.root, registry, { host: args.host, targets: args.targets, cache: args.cache, environmentBindings: preparation?.bindings, signal: cancellation.signal });
            emit({ ...summary(result), ...(preparation ? { preparation: preparationSummary(preparation) } : {}) }, args.json);
            return result.record.status === 'success' ? 0 : 1;
        }
        else if (command === 'check') {
            const { result, project } = await successfulSnapshot(args.root);
            const checks = [{ subject: result.record.runId, kind: 'source-integrity', status: 'pass', detail: 'Actual declared snapshot bytes match the successful source digest' }];
            for (const spec of project.order) {
                const node = result.record.nodes.find(node => node.id === spec.id);
                const inspection = await inspectArtifacts(spec, result.runDir, { protocolVersion: 1, artifacts: node.artifacts, diagnostics: [] });
                checks.push(...inspection.checks);
            }
            const failed = checks.some(check => check.status === 'fail');
            emit({ ...summary(result), status: failed ? 'failed' : 'success', checks, savedRunChecks: result.record.checks,
                loadingEvidence: result.record.nodes.map(node => ({ id: node.id, evidence: node.runtimeEvidence })),
                evidenceScope: { checks: 'current file/source inspection', savedRunChecks: 'original run observations', loadingEvidence: 'original run observations; no browser or worker launched' } }, args.json);
            return failed ? 1 : 0;
        }
        else {
            emit({ schemaVersion: 1, status: 'success', ...await exportBundle(args.root, args.destination) }, args.json);
        }
        return 0;
    }
    catch (error) {
        const structured = error instanceof ArtworkError ? { code: error.code, message: conciseMessage(error.message), ...(error.nodeId ? { nodeId: error.nodeId } : {}) } :
            { code: 'IO_ERROR', message: conciseMessage(error.message) };
        const inspectionFailure = ['INVALID_RUN_RECORD', 'BUNDLE_CHECK_FAILED'].includes(structured.code);
        const executionFailure = ['NODE_FAILED', 'ARTIFACT_CHECK_FAILED', 'WORKER_FAILED', 'WORKER_TIMEOUT', 'BROWSER_TIMEOUT'].includes(structured.code);
        const code = inspectionFailure || executionFailure || structured.code === 'IO_ERROR' ? 1 : 2;
        emit({ schemaVersion: 1, status: 'failed', error: structured }, json);
        return code;
    }
    finally {
        cancellation?.dispose();
    }
}
// Canonicalize both sides: npm bin links need to execute, imports must stay inert.
if (process.argv[1]) {
    const entry = await realpath(process.argv[1]).catch(() => null);
    if (entry !== null && entry === await realpath(fileURLToPath(import.meta.url)))
        process.exitCode = await main(process.argv.slice(2));
}
