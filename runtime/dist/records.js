import { randomUUID } from 'node:crypto';
import { readFile, realpath, rename, rm, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { ArtworkError } from './errors.js';
import { resolveInside } from './paths.js';
import { loadProject } from './project.js';
import { inspectArtifacts } from './artifacts.js';
import { normalizedJson, sourceDigest } from './snapshot.js';
function invalid(message, nodeId) { throw new ArtworkError('INVALID_RUN_RECORD', message, nodeId); }
function validateRunId(runId) {
    if (typeof runId !== 'string' || !/^[A-Za-z0-9_-]+$/.test(runId))
        invalid('Invalid latest pointer runId');
}
export async function writeRecord(result) {
    await writeFile(path.join(result.runDir, 'record.json'), normalizedJson(result.record), { flag: 'wx' });
}
/** Atomically amend a persisted run when final publication checks fail. */
export async function replaceRecord(result) {
    const recordPath = await resolveInside(result.runDir, 'record.json', true);
    const temporary = await resolveInside(result.runDir, `record.${randomUUID()}.tmp`, false);
    await writeFile(temporary, normalizedJson(result.record), { flag: 'wx' });
    try {
        await rename(temporary, recordPath);
    }
    finally {
        await rm(temporary, { force: true });
    }
}
/** Only a complete, checked, persisted successful run can become latest. */
async function verifiedRun(root, runId, supplied) {
    validateRunId(runId);
    try {
        const recordPath = await resolveInside(root, `generated/runs/${runId}/record.json`, true);
        const runDir = path.dirname(recordPath);
        const record = JSON.parse(await readFile(recordPath, 'utf8'));
        if (record.schemaVersion !== 1 || record.runId !== runId || record.status !== 'success' || record.error !== undefined)
            invalid('Latest requires a persisted successful record');
        if (!record.runtime ||
            typeof record.runtime.sourceHash !== 'string' || !/^[a-f0-9]{64}$/.test(record.runtime.sourceHash) ||
            typeof record.sourceDigest !== 'string' || !/^[a-f0-9]{64}$/.test(record.sourceDigest) ||
            !Number.isFinite(record.elapsedMs) || record.elapsedMs < 0)
            invalid('Latest requires complete runtime and source provenance');
        if (supplied && (await realpath(supplied.runDir) !== await realpath(runDir) || normalizedJson(supplied.record) !== normalizedJson(record))) {
            invalid('Supplied result differs from persisted record');
        }
        if (!Array.isArray(record.nodes) || !Array.isArray(record.checks) || record.checks.some(check => !check || !['pass', 'not-measured'].includes(check.status) || typeof check.subject !== 'string' || typeof check.kind !== 'string' || typeof check.detail !== 'string'))
            invalid('Latest requires passing checks');
        const project = await loadProject(path.join(runDir, 'snapshot'));
        if (await sourceDigest(project) !== record.sourceDigest)
            invalid('Successful snapshot source digest no longer matches its run');
        const exportNames = Object.keys(project.manifest.exports).sort();
        if (!record.exports || typeof record.exports !== 'object' || Array.isArray(record.exports) ||
            normalizedJson(Object.keys(record.exports).sort()) !== normalizedJson(exportNames))
            invalid('Latest requires complete export coverage');
        if (record.nodes.length !== project.order.length || new Set(record.nodes.map(node => node.id)).size !== record.nodes.length)
            invalid('Latest requires complete node records');
        const nodes = new Map(record.nodes.map(node => [node.id, node]));
        for (const spec of project.order) {
            const node = nodes.get(spec.id);
            if (!node || !['rendered', 'cached'].includes(node.status) || !node.artifacts || typeof node.artifacts !== 'object' || Array.isArray(node.artifacts))
                invalid(`Node ${spec.id} is not successful`, spec.id);
            await resolveInside(runDir, node.logPath, true);
            const response = { protocolVersion: 1, artifacts: node.artifacts, diagnostics: [] };
            const inspected = await inspectArtifacts(spec, runDir, response);
            if (inspected.checks.some(check => check.status === 'fail'))
                invalid(`Node ${spec.id} artifact inspection failed: ${inspected.checks.filter(check => check.status === 'fail').map(check => `${check.subject}: ${check.detail}`).join('; ')}`, spec.id);
            for (const [name, artifact] of Object.entries(inspected.artifacts)) {
                const saved = node.artifacts[name];
                if (artifact.sha256 !== saved.sha256)
                    invalid(`Artifact hash mismatch: ${spec.id}/${name}`, spec.id);
                if (artifact.width !== saved.width || artifact.height !== saved.height)
                    invalid(`Artifact dimensions mismatch: ${spec.id}/${name}`, spec.id);
                if (!record.checks.some(check => check.subject === `${spec.id}/${name}` && check.kind === 'file' && check.status === 'pass'))
                    invalid(`Missing file inspection check: ${spec.id}/${name}`, spec.id);
            }
        }
        for (const [name, ref] of Object.entries(project.manifest.exports)) {
            if (record.exports[name] !== nodes.get(ref.node).artifacts[ref.output].path)
                invalid(`Export ${name} does not reference its declared artifact`);
            await resolveInside(runDir, record.exports[name], true);
        }
        return { runDir, record };
    }
    catch (error) {
        if (error instanceof ArtworkError && error.code === 'INVALID_RUN_RECORD')
            throw error;
        throw new ArtworkError('INVALID_RUN_RECORD', `Cannot verify successful run ${runId}: ${error.message}`);
    }
}
export async function readLatest(root) {
    let pointer;
    try {
        const file = await resolveInside(root, 'generated/latest.json', false);
        try {
            pointer = JSON.parse(await readFile(file, 'utf8'));
        }
        catch (error) {
            if (error.code === 'ENOENT')
                return null;
            throw error;
        }
    }
    catch (error) {
        throw new ArtworkError('INVALID_RUN_RECORD', `Cannot read latest pointer: ${error.message}`);
    }
    if (!pointer || typeof pointer !== 'object' || Array.isArray(pointer))
        invalid('Invalid latest pointer');
    const runId = pointer.runId;
    validateRunId(runId);
    return verifiedRun(root, runId);
}
export async function replacePointer(root, runId) {
    validateRunId(runId);
    const temporary = await resolveInside(root, `generated/latest.${runId}.${randomUUID()}.tmp`, false);
    await writeFile(temporary, JSON.stringify({ runId }) + '\n', { flag: 'wx' });
    try {
        const latest = await resolveInside(root, 'generated/latest.json', false);
        await rename(temporary, latest);
    }
    finally {
        await rm(temporary, { force: true });
    }
}
export async function publishLatest(root, result) {
    if (!result || result.record.status !== 'success')
        invalid('Latest requires a successful result');
    const verified = await verifiedRun(root, result.record.runId, result);
    await replacePointer(root, verified.record.runId);
}
/** Read and fully verify an exact historical successful run. */
export async function readRun(root, runId) {
    validateRunId(runId);
    return verifiedRun(root, runId);
}
