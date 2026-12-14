import { spawn } from 'node:child_process';
import { createHash } from 'node:crypto';
import { once } from 'node:events';
import { createWriteStream } from 'node:fs';
import { mkdir, readFile, rm } from 'node:fs/promises';
import path from 'node:path';
import { finished } from 'node:stream/promises';
import { ArtworkError } from '../errors.js';
import { resolveInside } from '../paths.js';
const defaultTimeoutMs = 60_000;
const tailBytes = 4096;
const probeBytes = 65_536;
const killDelayMs = 500;
/** Owns the direct child only. Workers must not leave independent background jobs. */
async function execute(executable, args, cwd, timeoutMs, nodeId, signal, log) {
    if (signal?.aborted)
        throw new ArtworkError('WORKER_ABORTED', 'Worker aborted before starting', nodeId);
    if (!Number.isFinite(timeoutMs) || timeoutMs <= 0)
        throw new ArtworkError('WORKER_START', 'timeoutMs must be positive and finite', nodeId);
    return new Promise((resolve, reject) => {
        const child = spawn(executable, args, { shell: false, cwd });
        let failure;
        let tail = Buffer.alloc(0);
        const stdout = [];
        let stdoutBytes = 0;
        let killTimer;
        const terminate = (code, message) => {
            if (failure)
                return;
            failure = { code, message };
            child.kill('SIGTERM');
            killTimer = setTimeout(() => child.kill('SIGKILL'), killDelayMs);
        };
        const abort = () => terminate('WORKER_ABORTED', 'Worker aborted');
        const logError = (error) => terminate('WORKER_LOG', `Cannot write worker.log: ${error.message}`);
        const timeout = setTimeout(() => terminate('WORKER_TIMEOUT', `Worker timed out after ${timeoutMs}ms`), timeoutMs);
        signal?.addEventListener('abort', abort, { once: true });
        log?.on('error', logError);
        const keepTail = (chunk) => {
            tail = Buffer.concat([tail, chunk]).subarray(-tailBytes);
        };
        child.stdout.on('data', (chunk) => {
            keepTail(chunk);
            if (!log) {
                stdoutBytes += chunk.length;
                if (stdoutBytes > probeBytes)
                    terminate('WORKER_RESPONSE', 'Environment probe output exceeds 64KiB');
                else
                    stdout.push(chunk);
            }
        });
        child.stderr.on('data', keepTail);
        // pipe applies backpressure so a chatty worker cannot buffer its whole log in memory.
        if (log) {
            child.stdout.pipe(log, { end: false });
            child.stderr.pipe(log, { end: false });
        }
        child.on('error', error => {
            failure ??= { code: 'WORKER_START', message: `Cannot start ${executable}: ${error.message}` };
        });
        child.on('close', (code, exitSignal) => {
            clearTimeout(timeout);
            if (killTimer)
                clearTimeout(killTimer);
            signal?.removeEventListener('abort', abort);
            log?.removeListener('error', logError);
            if (!failure && code !== 0)
                failure = { code: 'WORKER_EXIT', message: `Worker exited with ${exitSignal ? `signal ${exitSignal}` : `code ${code}`}` };
            if (failure) {
                const detail = tail.toString('utf8').trim();
                reject(new ArtworkError(failure.code, `${failure.message}${detail ? `\n${detail}` : ''}`, nodeId));
            }
            else
                resolve(Buffer.concat(stdout).toString('utf8'));
        });
        if (signal?.aborted)
            abort();
    });
}
function object(value) {
    return value !== null && typeof value === 'object' && !Array.isArray(value);
}
export function responseProtocol(raw, nodeId) {
    const invalid = detail => { throw new ArtworkError('WORKER_RESPONSE', detail, nodeId); };
    if (!object(raw) || raw.protocolVersion !== 1 || !object(raw.artifacts) ||
        !Array.isArray(raw.diagnostics) || !raw.diagnostics.every(item => typeof item === 'string')) {
        invalid('Expected protocolVersion 1, artifact object and string diagnostics');
    }
    for (const [name, artifact] of Object.entries(raw.artifacts)) {
        if (!/^[A-Za-z0-9_-]+$/.test(name) || !object(artifact) ||
            typeof artifact.path !== 'string' || typeof artifact.mediaType !== 'string' || !artifact.mediaType.trim()) {
            invalid(`Invalid artifact ${name}: expected name, path and mediaType`);
        }
        for (const [key, length] of [['viewBox', 4], ['transform', 6]]) {
            const value = artifact[key];
            if (value !== undefined && (!Array.isArray(value) || value.length !== length ||
                !value.every(item => typeof item === 'number' && Number.isFinite(item))))
                invalid(`Invalid ${name}.${key}`);
        }
        for (const key of ['editable', 'losses']) {
            const value = artifact[key];
            if (value !== undefined && (!Array.isArray(value) || !value.every(item => typeof item === 'string')))
                invalid(`Invalid ${name}.${key}`);
        }
        if (artifact.role !== undefined && typeof artifact.role !== 'string')
            invalid(`Invalid ${name}.role`);
    }
    return raw;
}
export async function runWorker(executable, args, context) {
    const nodeId = context.node.id;
    let log;
    let logFinished;
    try {
        if (context.signal?.aborted)
            throw new ArtworkError('WORKER_ABORTED', 'Worker aborted before starting', nodeId);
        await mkdir(context.workDir, { recursive: true });
        // A reused context must receive a fresh response from this invocation.
        await rm(context.responsePath, { force: true });
        log = createWriteStream(path.join(context.workDir, 'worker.log'), { flags: 'w' });
        // Listen through protocol parsing as well as execution: buffered log writes
        // may finish after the child closes. Handle rejection now, await it in finally.
        logFinished = finished(log, { cleanup: true });
        void logFinished.catch(() => { });
        await once(log, 'open');
        await execute(executable, args, context.projectRoot, context.host.timeoutMs ?? defaultTimeoutMs, nodeId, context.signal, log);
        let raw;
        try {
            raw = JSON.parse(await readFile(context.responsePath, 'utf8'));
        }
        catch (error) {
            throw new ArtworkError('WORKER_RESPONSE', `Cannot read worker response: ${error.message}`, nodeId);
        }
        const response = responseProtocol(raw, nodeId);
        for (const artifact of Object.values(response.artifacts)) {
            // Check real filesystem confinement; existence/format/visual checks belong to the core.
            await resolveInside(context.request.outputDir, artifact.path, false);
        }
        return response;
    }
    catch (error) {
        throw new ArtworkError(error instanceof ArtworkError ? error.code : 'WORKER_START', error.message, nodeId);
    }
    finally {
        if (log) {
            log.end();
            try {
                await logFinished;
            }
            catch (error) {
                throw new ArtworkError('WORKER_LOG', `Cannot close worker.log: ${error.message}`, nodeId);
            }
        }
    }
}
/** Evidence is emitted by the selected interpreter; executable overrides never fall back. */
export async function probeEnvironment(backend, adapterVersion, executable, args, host, project) {
    try {
        const evidence = JSON.parse(await execute(executable, args, project.root, host.timeoutMs ?? defaultTimeoutMs));
        if (!object(evidence) || !['executable', 'version', 'platform', 'arch'].every(key => typeof evidence[key] === 'string' && evidence[key])) {
            throw new Error('Interpreter did not return complete environment evidence');
        }
        if (!/^\d+\.\d+\.\d+$/.test(evidence.version))
            throw new Error('Interpreter version must have numeric major.minor.patch');
        const version = evidence.version.split('.').map(Number);
        if (backend === 'node' ? version[0] < 22 : version[0] < 3 || (version[0] === 3 && version[1] < 10)) {
            throw new Error(`Requires ${backend === 'node' ? 'Node 22+' : 'Python 3.10+'}; selected interpreter is ${evidence.version}`);
        }
        const dependencies = {};
        for (const relative of [...project.manifest.dependencies].sort()) {
            const file = await resolveInside(project.root, relative, true);
            dependencies[relative] = createHash('sha256').update(await readFile(file)).digest('hex');
        }
        const observed = { ...evidence, dependencies };
        // Declarations identify intended packages, not actual loaded native binaries.
        // Until a backend can attest those contents, any declaration is conservative.
        const cacheEligible = project.manifest.dependencies.length === 0;
        return {
            backend, adapterVersion, evidence: observed, cacheEligible,
            fingerprint: createHash('sha256').update(JSON.stringify({ backend, adapterVersion, evidence: observed })).digest('hex'),
            ...(cacheEligible ? {} : { cacheReason: 'Declared third-party dependency contents are not verified in the actual interpreter environment' }),
        };
    }
    catch (error) {
        throw new ArtworkError('ENVIRONMENT_UNAVAILABLE', `${backend}: ${error.message}`);
    }
}
export async function entryPath(context) {
    try {
        return await resolveInside(context.projectRoot, context.node.entry, true);
    }
    catch (error) {
        throw new ArtworkError(error instanceof ArtworkError ? error.code : 'INVALID_PATH', error.message, context.node.id);
    }
}
