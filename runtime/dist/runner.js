import { createHash, randomUUID } from 'node:crypto';
import { appendFile, lstat, mkdir, open, readFile, readdir, realpath, rm, stat, symlink, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { ArtworkError } from './errors.js';
import { orderNodes } from './graph.js';
import { loadProject } from './project.js';
import { resolveInside } from './paths.js';
import { inspectArtifacts } from './artifacts.js';
import { cacheKey, restoreCachedNode, storeCachedNode } from './cache.js';
import { assertSourceIntegrity, normalizedJson, snapshotProject } from './snapshot.js';
import { publishLatest, replaceRecord, writeRecord } from './records.js';
/** Fingerprint the actual source/dist tree executing this run, not worker logs. */
async function runtimeIdentity() {
    const directory = path.dirname(fileURLToPath(import.meta.url));
    const packageBytes = await readFile(path.join(directory, '../package.json'));
    const digest = createHash('sha256').update(packageBytes);
    const visit = async (dir) => {
        for (const entry of (await readdir(dir, { withFileTypes: true })).sort((a, b) => a.name < b.name ? -1 : a.name > b.name ? 1 : 0)) {
            const file = path.join(dir, entry.name);
            if (entry.isDirectory())
                await visit(file);
            else if (entry.isFile())
                digest.update(normalizedJson({ path: path.relative(directory, file).split(path.sep).join('/'),
                    sha256: createHash('sha256').update(await readFile(file)).digest('hex') }));
        }
    };
    await visit(directory);
    return { sourceHash: digest.digest('hex') };
}
async function ownedDirectory(root, relative) {
    const directory = path.join(root, relative);
    await mkdir(directory, { recursive: true });
    const actual = await realpath(directory), difference = path.relative(root, actual);
    if (path.isAbsolute(difference) || difference === '..' || difference.startsWith(`..${path.sep}`))
        throw new ArtworkError('INVALID_PATH', `${relative} resolves outside the project`);
    return directory;
}
async function linkNodeDependencies(projectRoot, dependencyRoot) {
    const source = path.join(dependencyRoot, 'node_modules');
    try {
        if (!(await stat(source)).isDirectory())
            throw new ArtworkError('INVALID_PATH', 'Prepared node_modules must be a directory');
    }
    catch (error) {
        if (error.code === 'ENOENT')
            return;
        throw error;
    }
    const target = path.join(projectRoot, 'node_modules');
    // Explicitly declared node_modules sources have already been copied; do not
    // replace them with a machine dependency link.
    try {
        await lstat(target);
        return;
    }
    catch (error) {
        if (error.code !== 'ENOENT')
            throw error;
    }
    await symlink(await realpath(source), target, 'dir');
}
function handoff(artifact) {
    const { absolutePath, sha256, mediaType, width, height, role, viewBox, transform, editable, losses } = artifact;
    const meta = { ...(role === undefined ? {} : { role }), ...(viewBox === undefined ? {} : { viewBox }),
        ...(transform === undefined ? {} : { transform }), ...(editable === undefined ? {} : { editable }), ...(losses === undefined ? {} : { losses }) };
    return { ...meta, path: absolutePath, sha256, mediaType, ...(width === undefined ? {} : { width }), ...(height === undefined ? {} : { height }) };
}
function recordedArtifacts(artifacts, runDir) {
    return Object.fromEntries(Object.entries(artifacts).map(([name, artifact]) => {
        const { id: _id, absolutePath, ...saved } = artifact;
        return [name, { ...saved, path: path.relative(runDir, absolutePath).split(path.sep).join('/') }];
    }));
}
/** Resolve executable paths once, while preserving bare PATH names and venv symlinks. */
function nativeHost(root, supplied) {
    const selection = (value) => value.includes('/') || value.includes('\\') || value === '.' || value === '..'
        ? path.resolve(root, value) : value;
    return { ...supplied, node: selection(supplied.node ?? process.execPath),
        python: selection(supplied.python ?? process.env.CODE2IMAGE_PYTHON ?? 'python3') };
}
/** Validate the whole graph and selected environment before executing any code. */
export async function renderProject(root, registry, options) {
    const loaded = await loadProject(root);
    loaded.order = orderNodes(loaded.manifest, options.targets);
    const host = nativeHost(loaded.root, options.host);
    const generated = await ownedDirectory(loaded.root, 'generated');
    const lockPath = await resolveInside(loaded.root, 'generated/render.lock', false);
    let lock;
    try {
        lock = await open(lockPath, 'wx');
    }
    catch (error) {
        if (error.code === 'EEXIST')
            throw new ArtworkError('RUN_IN_PROGRESS', `Artwork already has generated/render.lock. Verify its PID/host and active jobs manually before removing a crash residue lock: ${lockPath}`);
        throw new ArtworkError('RUN_LOCK', `Cannot acquire render lock: ${error.message}`);
    }
    try {
        await lock.writeFile(normalizedJson({ pid: process.pid, startedAt: new Date().toISOString() }));
        const environments = new Map();
        const legacyEnvironments = new Map();
        const hosts = new Map();
        for (const node of loaded.order) {
            if (options.signal?.aborted)
                throw new ArtworkError('WORKER_ABORTED', 'Run aborted before environment probe', node.id);
            const binding = Object.hasOwn(options.environmentBindings ?? {}, node.id) ? options.environmentBindings[node.id] : undefined;
            const nodeHost = binding ? nativeHost(loaded.root, { ...host, ...binding.host }) : host;
            hosts.set(node.id, nodeHost);
            const adapter = registry.get(node.backend);
            try {
                // Native probes hash declaration files against the source root. Their
                // interpreter comes from this node's binding; managed package probes
                // and versions are preserved separately in binding evidence.
                let environment = !binding ? legacyEnvironments.get(node.backend) : undefined;
                environment ??= await adapter.probe(nodeHost, loaded);
                if (!binding)
                    legacyEnvironments.set(node.backend, environment);
                else {
                    const boundEvidence = { host: { ...nodeHost }, dependencyRoot: path.resolve(loaded.root, binding.dependencyRoot),
                        evidence: binding.evidence, hasThirdPartyDependencies: binding.hasThirdPartyDependencies };
                    environment = { ...environment, evidence: { ...environment.evidence, binding: boundEvidence },
                        fingerprint: createHash('sha256').update(normalizedJson({ fingerprint: environment.fingerprint, binding: boundEvidence })).digest('hex'),
                        ...(binding.hasThirdPartyDependencies ? { cacheEligible: false, cacheReason: 'Prepared third-party dependencies do not attest deterministic drawing output' } : {}) };
                }
                environments.set(node.id, environment);
            }
            catch (error) {
                throw new ArtworkError(error instanceof ArtworkError ? error.code : 'ENVIRONMENT_UNAVAILABLE', `${node.backend}: ${error.message}`, node.id);
            }
        }
        const runId = randomUUID();
        await ownedDirectory(loaded.root, 'generated/runs');
        const runDir = path.join(generated, 'runs', runId);
        await mkdir(runDir);
        const started = performance.now();
        const snapshot = await snapshotProject(loaded, runDir);
        const project = snapshot.project;
        if (project.order.some(node => node.backend === 'node' && !Object.hasOwn(options.environmentBindings ?? {}, node.id)))
            await linkNodeDependencies(project.root, loaded.root);
        const result = { runDir, record: { schemaVersion: 1, runtime: await runtimeIdentity(), runId, status: 'success',
                sourceDigest: snapshot.sourceDigest, elapsedMs: 0, nodes: [], checks: [], exports: Object.create(null) } };
        try {
            await options.onSnapshot?.({ project, runDir, sourceDigest: snapshot.sourceDigest });
        }
        catch (error) {
            result.record.status = 'failed';
            result.record.error = { code: 'SNAPSHOT_CALLBACK_FAILED', message: error.message };
            result.record.checks.push({ subject: runId, kind: 'snapshot', status: 'fail', detail: error.message });
        }
        const produced = new Map();
        for (const node of project.order) {
            if (result.record.status === 'failed')
                break;
            const nodeStarted = performance.now();
            const workDir = path.join(runDir, 'nodes', node.id);
            const outputDir = path.join(workDir, 'output');
            await mkdir(outputDir, { recursive: true });
            const logPath = path.relative(runDir, path.join(workDir, 'worker.log')).split(path.sep).join('/');
            await writeFile(path.join(runDir, logPath), '');
            const params = Object.fromEntries(node.paramKeys.map(key => [key, project.params[key]]));
            const nodeRecord = { id: node.id, status: 'rendered', elapsedMs: 0, environment: environments.get(node.id),
                runtimeEvidence: {}, params, artifacts: Object.create(null), logPath };
            result.record.nodes.push(nodeRecord);
            let cacheNotice;
            try {
                if (options.signal?.aborted)
                    throw new ArtworkError('WORKER_ABORTED', 'Run aborted before starting node', node.id);
                const binding = Object.hasOwn(options.environmentBindings ?? {}, node.id) ? options.environmentBindings[node.id] : undefined;
                const dependencyRoot = binding ? path.resolve(loaded.root, binding.dependencyRoot) : loaded.root;
                let nodeProject = project;
                if (binding) {
                    await assertSourceIntegrity(project, snapshot.sourceDigest);
                    const modules = await stat(path.join(dependencyRoot, 'node_modules')).catch(error => {
                        if (error.code === 'ENOENT')
                            return undefined;
                        throw error;
                    });
                    // ESM resolves imports relative to the entry source, so each npm
                    // node needs its own source tree and its own vendor link.
                    if (modules) {
                        if (!modules.isDirectory())
                            throw new ArtworkError('INVALID_PATH', 'Prepared node_modules must be a directory');
                        const privateSnapshot = await snapshotProject(project, workDir);
                        nodeProject = privateSnapshot.project;
                        if (privateSnapshot.sourceDigest !== snapshot.sourceDigest)
                            throw new ArtworkError('SOURCE_INTEGRITY', 'Private snapshot differs from captured source');
                        await linkNodeDependencies(nodeProject.root, dependencyRoot);
                    }
                    await assertSourceIntegrity(nodeProject, snapshot.sourceDigest);
                }
                const inputs = Object.create(null);
                for (const [name, input] of Object.entries(node.inputs)) {
                    if ('node' in input)
                        inputs[name] = handoff(produced.get(input.node)[input.output]);
                    else {
                        const inputPath = await resolveInside(nodeProject.root, input.file, true);
                        inputs[name] = { path: inputPath, sha256: createHash('sha256').update(await readFile(inputPath)).digest('hex') };
                    }
                }
                const context = { projectRoot: nodeProject.root, dependencyRoot, node,
                    request: { protocolVersion: 1, nodeId: node.id, canvas: project.manifest.canvas, params, inputs, outputDir },
                    requestPath: path.join(workDir, 'request.json'), responsePath: path.join(workDir, 'response.json'),
                    workDir, host: hosts.get(node.id), environment: nodeRecord.environment, signal: options.signal };
                await writeFile(context.requestPath, normalizedJson(context.request));
                const environment = nodeRecord.environment;
                // Eligibility is evidence supplied by the adapter, not a proof that
                // native code is pure. Browser resources are outside the source fingerprint.
                const cacheAllowed = options.cache && node.cache?.deterministic && environment.cacheEligible && node.backend !== 'browser';
                let cacheDir, key;
                if (cacheAllowed) {
                    try {
                        cacheDir = await ownedDirectory(loaded.root, 'generated/cache');
                    }
                    catch (error) {
                        cacheNotice = `Cache disabled: cannot use generated/cache: ${error.message}`;
                    }
                }
                if (cacheDir) {
                    const sourceHashes = Object.create(null);
                    for (const relative of new Set([...node.sources, ...project.manifest.dependencies])) {
                        sourceHashes[relative] = createHash('sha256').update(await readFile(await resolveInside(nodeProject.root, relative, true))).digest('hex');
                    }
                    const inputHashes = Object.fromEntries(Object.entries(inputs).map(([name, input]) => {
                        // Handoff metadata can affect native workers too; absolute run
                        // paths must never invalidate otherwise identical input content.
                        const { path: _path, ...content } = input;
                        return [name, createHash('sha256').update(normalizedJson(content)).digest('hex')];
                    }));
                    key = cacheKey({ node, canvas: project.manifest.canvas, params, sourceHashes, inputHashes,
                        environment: { ...environment, fingerprint: createHash('sha256').update(normalizedJson({
                                fingerprint: environment.fingerprint, runtime: result.record.runtime
                            })).digest('hex') } });
                }
                const cached = key && cacheDir ? await restoreCachedNode(cacheDir, key, outputDir, node) : null;
                let adapterResult;
                try {
                    adapterResult = cached ? { response: cached, checks: [], evidence: {} } : await registry.get(node.backend).run(context);
                }
                finally {
                    // Check before accepting outputs or writing cache entries, including
                    // partial runs and workers which also throw an execution error.
                    if (binding)
                        await assertSourceIntegrity(nodeProject, snapshot.sourceDigest);
                }
                if (cached) {
                    nodeRecord.status = 'cached';
                    result.record.checks.push({ subject: node.id, kind: 'cache', status: 'pass', detail: 'Restored private copies with verified hashes and declared formats' });
                    await appendFile(path.join(runDir, logPath), 'Cache hit: worker execution skipped; restored artifact hashes and formats checked.\n');
                }
                nodeRecord.runtimeEvidence = adapterResult.evidence;
                result.record.checks.push(...adapterResult.checks);
                // Custom adapters share the file protocol, even if their response was
                // produced in process. Preserve it alongside the request for inspection.
                await writeFile(context.responsePath, normalizedJson(adapterResult.response));
                const inspection = await inspectArtifacts(node, outputDir, adapterResult.response);
                result.record.checks.push(...inspection.checks);
                produced.set(node.id, inspection.artifacts);
                nodeRecord.artifacts = recordedArtifacts(inspection.artifacts, runDir);
                const failures = [...adapterResult.checks, ...inspection.checks].filter(check => check.status === 'fail');
                if (failures.length)
                    throw new ArtworkError('ARTIFACT_CHECK_FAILED', failures.map(check => `${check.subject}: ${check.detail}`).join('; '), node.id);
                if (!cached && key && cacheDir) {
                    try {
                        await storeCachedNode(cacheDir, key, outputDir, adapterResult.response);
                    }
                    catch (error) {
                        await appendFile(path.join(runDir, logPath), `Cache storage skipped: ${error.message}\n`);
                    }
                }
            }
            catch (error) {
                nodeRecord.status = 'failed';
                const code = error instanceof ArtworkError ? error.code : 'NODE_FAILED';
                const message = `Node ${node.id}; logs: ${logPath}: ${error.message}`;
                result.record.status = 'failed';
                result.record.error = { code, message, nodeId: node.id };
                result.record.checks.push({ subject: node.id, kind: 'execution', status: 'fail', detail: message });
                await appendFile(path.join(runDir, logPath), `\n${message}\n`);
            }
            finally {
                // Native workers truncate worker.log on startup; preserve optional
                // cache setup diagnostics after execution, including failed workers.
                if (cacheNotice)
                    await appendFile(path.join(runDir, logPath), `\n${cacheNotice}\n`);
                nodeRecord.elapsedMs = performance.now() - nodeStarted;
            }
            if (result.record.status === 'failed')
                break;
        }
        const selected = options.targets ?? Object.keys(project.manifest.exports);
        for (const name of selected) {
            const ref = project.manifest.exports[name];
            const artifact = produced.get(ref.node)?.[ref.output];
            if (artifact)
                result.record.exports[name] = path.relative(runDir, artifact.absolutePath).split(path.sep).join('/');
        }
        result.record.elapsedMs = performance.now() - started;
        await writeRecord(result);
        const complete = Object.keys(project.manifest.exports).every(name => Object.hasOwn(result.record.exports, name));
        if (result.record.status === 'success' && complete) {
            try {
                await publishLatest(loaded.root, result);
            }
            catch (error) {
                // Final checks can detect an earlier artifact changed by a downstream
                // worker. Preserve the run and report its owner rather than leave a
                // successful record for a run that was refused publication.
                const nodeId = error instanceof ArtworkError ? error.nodeId : undefined;
                const nodeRecord = result.record.nodes.find(node => node.id === nodeId);
                const location = nodeRecord ? `Node ${nodeId}; logs: ${nodeRecord.logPath}` : `Run ${runId}`;
                const message = `${location}; final publication failed: ${error.message}`;
                result.record.status = 'failed';
                result.record.error = { code: error instanceof ArtworkError ? error.code : 'PUBLICATION_FAILED', message,
                    ...(nodeId === undefined ? {} : { nodeId }) };
                result.record.checks.push({ subject: nodeId ?? runId, kind: 'integrity', status: 'fail', detail: message });
                if (nodeRecord) {
                    nodeRecord.status = 'failed';
                    await appendFile(path.join(runDir, nodeRecord.logPath), `\n${message}\n`);
                }
                result.record.elapsedMs = performance.now() - started;
                await replaceRecord(result);
            }
        }
        return result;
    }
    finally {
        await lock.close();
        await rm(lockPath, { force: true });
    }
}
