import { bundleEvidence, discoverBundle } from './bundle.js';
import { randomUUID } from 'node:crypto';
import { lstat, mkdir, readFile, realpath, rm, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { ArtworkError } from '../errors.js';
import { orderNodes } from '../graph.js';
import { loadProject } from '../project.js';
import { resolveInside } from '../paths.js';
import { validateEnvironmentFile } from './manifest.js';
import { digest, environmentIdentity, nodeIdentity, pythonIdentity } from './identity.js';
import { npmPlan } from './npm.js';
import { pythonPlan } from './python.js';
import { browserPlan } from './browser.js';
export function defaultEnvironmentCacheRoot() {
    return path.resolve(process.env.CODE2IMAGE_ENV_CACHE ?? (process.env.XDG_CACHE_HOME ? path.join(process.env.XDG_CACHE_HOME, 'code2image') : path.join(os.homedir(), '.cache/code2image')));
}
async function exists(file) {
    try {
        await lstat(file);
        return true;
    }
    catch (error) {
        if (error.code === 'ENOENT')
            return false;
        throw error;
    }
}
function diagnostic(error) {
    if (error instanceof ArtworkError)
        return { code: error.code, message: error.message };
    // Filesystem/library errors may include URLs or inherited credentials: keep routine diagnostics bounded.
    return { code: 'ENVIRONMENT_UNAVAILABLE', message: 'Selected environment resource could not be prepared or probed' };
}
async function realize(plan, profileId, options) {
    const started = Date.now();
    const actions = [];
    const receipt = { schemaVersion: 1, id: plan.id, profileId, status: 'missing', source: 'unprepared', elapsedMs: 0, evidence: plan.evidence };
    const cacheRoot = path.resolve(options.cacheRoot ?? defaultEnvironmentCacheRoot());
    const entry = path.join(cacheRoot, 'environments', plan.id);
    const lock = path.join(cacheRoot, 'locks', plan.id + '.lock');
    const ready = (value, source) => {
        receipt.status = 'ready';
        receipt.source = source;
        receipt.evidence = value.evidence;
        return { receipt, value, actions };
    };
    try {
        if (options.signal?.aborted)
            throw new ArtworkError('ENVIRONMENT_ABORTED', 'Preparation aborted before starting');
        if ((plan.explicit || !options.isolated) && plan.existing) {
            const existing = await plan.existing();
            if (existing)
                return ready(existing, 'existing');
            if (plan.explicit)
                throw new ArtworkError('ENVIRONMENT_UNAVAILABLE', 'Explicit environment requirements are unavailable; select a compatible prepared environment');
        }
        if (await exists(lock)) {
            let owner = 'owner information unavailable';
            try {
                const value = JSON.parse(await readFile(path.join(lock, 'owner.json'), 'utf8'));
                owner = `owner pid ${value.pid}, started ${value.started}`;
            }
            catch { }
            throw new ArtworkError('ENVIRONMENT_BUSY', `Environment writer lock: ${lock}; ${owner}; retry after the writer finishes; existing locks are never removed automatically`);
        }
        if (await exists(entry)) {
            receipt.logPath = path.join(entry, 'install.log');
            try {
                const marker = JSON.parse(await readFile(path.join(entry, 'ready.json'), 'utf8'));
                const owner = JSON.parse(await readFile(path.join(entry, 'owner.json'), 'utf8'));
                if (marker.schemaVersion !== 1 || marker.id !== plan.id || marker.status !== 'ready' || owner.manager !== 'code2image' || owner.id !== plan.id || (await lstat(entry)).isSymbolicLink())
                    throw new Error('Invalid marker or ownership');
                return ready(await plan.probe(entry), 'cache');
            }
            catch {
                throw new ArtworkError('ENVIRONMENT_INVALID_CACHE', `Environment cache is incomplete or failed its actual package/runtime probes: ${entry}; diagnostics are preserved; choose a new cache root or explicitly remove this owned entry after inspection`);
            }
        }
        if (plan.largeAction) {
            const destination = path.join(entry, 'browsers');
            actions.push({ ...plan.largeAction, destination, env: { PLAYWRIGHT_BROWSERS_PATH: destination } });
            if (!options.allowLarge?.includes('chromium')) {
                receipt.status = 'needs-confirmation';
                return { receipt, actions };
            }
        }
        if (options.checkOnly)
            return { receipt, actions };
        await mkdir(path.dirname(lock), { recursive: true });
        try {
            await mkdir(lock);
        }
        catch (error) {
            if (error.code === 'EEXIST')
                throw new ArtworkError('ENVIRONMENT_BUSY', `Environment writer lock: ${lock}; retry after its owner finishes`);
            throw error;
        }
        const token = randomUUID();
        const ownership = { manager: 'code2image', id: plan.id, token, pid: process.pid, started: new Date().toISOString() };
        try {
            await writeFile(path.join(lock, 'owner.json'), JSON.stringify(ownership));
            await mkdir(path.dirname(entry), { recursive: true });
            // Exclusive entry creation means this invocation never replaces someone else's files.
            try {
                await mkdir(entry);
            }
            catch (error) {
                if (error.code === 'EEXIST')
                    throw new ArtworkError('ENVIRONMENT_INVALID_CACHE', `Environment entry already exists: ${entry}; inspect it or select a new cache root`);
                throw error;
            }
            await writeFile(path.join(entry, 'owner.json'), JSON.stringify(ownership));
            receipt.logPath = path.join(entry, 'install.log');
            await plan.install(entry, receipt.logPath);
            const value = await plan.probe(entry);
            // A final receipt is the completion marker and is written only after all actual probes pass.
            ready(value, 'installed');
            receipt.elapsedMs = Date.now() - started;
            await writeFile(path.join(entry, 'ready.json'), JSON.stringify(receipt, null, 2), { flag: 'wx' });
            return { receipt, value, actions };
        }
        finally {
            // Only release this invocation's lock; stale/external locks are preserved.
            try {
                const current = JSON.parse(await readFile(path.join(lock, 'owner.json'), 'utf8'));
                if (current.token === token)
                    await rm(lock, { recursive: true });
            }
            catch { }
        }
    }
    catch (error) {
        receipt.status = 'failed';
        receipt.error = diagnostic(error);
        return { receipt, actions };
    }
    finally {
        receipt.elapsedMs = Date.now() - started;
    }
}
async function runtimePlan(root, runtime, options) {
    const bundle = await discoverBundle(runtime, root, options);
    const selectedOptions = bundle && runtime === 'node' ? { ...options, host: { ...options.host, node: bundle.paths.node } } : options;
    const actual = runtime === 'node' ? await nodeIdentity(selectedOptions, root) : await pythonIdentity(bundle?.paths.python ?? options.host.python ?? process.env.CODE2IMAGE_PYTHON ?? options.basePython ?? 'python3', options, root);
    const host = { ...options.host, [runtime]: actual.executable };
    const evidence = { provider: runtime, providerVersion: '1', interpreter: actual, ...(bundle ? bundleEvidence(bundle) : {}) };
    const value = { host, dependencyRoot: root, evidence, hasThirdPartyDependencies: false };
    return { id: environmentIdentity([], evidence, ''), evidence, explicit: true, existing: async () => value, probe: async () => value,
        install: async () => { throw new ArtworkError('ENVIRONMENT_UNAVAILABLE', 'A runtime must be available before package preparation'); } };
}
async function prepareProfiles(root, selected, options) {
    const started = Date.now();
    const result = { scope: 'declared-requirements', status: 'ready', bindings: {}, receipts: [], elapsedMs: 0, actions: [] };
    for (const [groupId, { profile, runtime, nodes }] of selected) {
        const profileId = groupId.split(':')[0];
        const resources = [];
        try {
            if (profile.npm)
                resources.push(await realize(await npmPlan(root, profile, options), profileId, options));
            else if (profile.python)
                resources.push(await realize(await pythonPlan(root, profile, options), profileId, options));
            else if (runtime !== 'browser')
                resources.push(await realize(await runtimePlan(root, runtime, options), profileId, options));
            if (runtime === 'browser')
                resources.push(await realize(await browserPlan(root, options), profileId, { ...options, isolated: false }));
        }
        catch (error) {
            resources.push({ receipt: { schemaVersion: 1, id: digest(JSON.stringify(profile)), profileId, status: 'failed', source: 'unprepared', evidence: {}, elapsedMs: Date.now() - started, error: diagnostic(error) }, actions: [] });
        }
        result.receipts.push(...resources.map(resource => resource.receipt));
        result.actions.push(...resources.flatMap(resource => resource.actions));
        if (resources.every(resource => resource.value)) {
            const values = resources.map(resource => resource.value);
            const evidence = Object.assign({}, ...values.map(value => value.evidence), { profileId, source: resources[0].receipt.source, environmentId: resources[0].receipt.id });
            const binding = { host: Object.assign({}, options.host, ...values.map(value => value.host)),
                dependencyRoot: values[0].dependencyRoot, evidence, hasThirdPartyDependencies: values.some(value => value.hasThirdPartyDependencies) };
            for (const node of nodes)
                Object.defineProperty(result.bindings, node, { value: binding, enumerable: true, writable: true, configurable: true });
        }
    }
    // Failure is strongest; confirmation is more actionable than a generic missing prerequisite.
    for (const status of ['failed', 'needs-confirmation', 'missing']) {
        if (result.receipts.some(receipt => receipt.status === status)) {
            result.status = status;
            break;
        }
    }
    result.elapsedMs = Date.now() - started;
    return result;
}
export async function prepareProject(root, options) {
    const project = await loadProject(root);
    const selected = new Map();
    if (project.environment)
        for (const node of orderNodes(project.manifest, options.targets)) {
            if (!Object.hasOwn(project.environment.nodes, node.id))
                continue;
            const profileId = project.environment.nodes[node.id];
            const profile = project.environment.profiles[profileId];
            const runtime = profile.runtime ?? (['node', 'python', 'browser'].includes(node.backend) ? node.backend : profile.python ? 'python' : 'node');
            // The same profile may serve npm browser and Node nodes without installing its packages twice.
            const key = `${profileId}:${runtime}`;
            const existing = selected.get(key);
            if (existing)
                existing.nodes.push(node.id);
            else
                selected.set(key, { profile, runtime, nodes: [node.id] });
        }
    return prepareProfiles(project.root, selected, options);
}
export async function prepareProfileFile(file, profileId, options) {
    const actualFile = await realpath(file);
    const root = path.dirname(actualFile);
    const environment = validateEnvironmentFile(JSON.parse(await readFile(actualFile, 'utf8')));
    if (!Object.hasOwn(environment.profiles, profileId))
        throw new ArtworkError('INVALID_ENVIRONMENT', `Unknown standalone profile: ${profileId}`);
    const profile = environment.profiles[profileId];
    // Read confinement failures are declaration errors, consistent with project loading.
    for (const relative of profile.npm ? [profile.npm.packageJson, profile.npm.lockFile] : profile.python ? [profile.python.requirements] : [])
        await resolveInside(root, relative, true);
    const runtime = profile.runtime ?? (profile.python ? 'python' : 'node');
    return prepareProfiles(root, new Map([[profileId, { profile, runtime, nodes: ['standalone'] }]]), options);
}
