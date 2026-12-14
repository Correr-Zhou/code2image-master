import { createHash } from 'node:crypto';
import { readFile, realpath, writeFile } from 'node:fs/promises';
import { fileURLToPath, pathToFileURL } from 'node:url';
import type { AdapterContext, AdapterResult, BackendAdapter, EnvironmentInfo, HostConfig, LoadedProject } from '../contract.js';
import { ArtworkError } from '../errors.js';
import { validateJsonObject } from '../graph.js';
import { responseProtocol } from './process.js';

function object(value: unknown): value is Record<string, unknown> {
  return value !== null && typeof value === 'object' && !Array.isArray(value);
}
function diagnostic(error: unknown): string {
  try {
    return (error instanceof Error ? error.message : String(error)).split(/\r?\n/, 1)[0].slice(0, 1000);
  } catch { return 'External adapter threw an unreadable value'; }
}
function validateResult(value: unknown, operation: 'probe' | 'run', id: string): asserts value is EnvironmentInfo | AdapterResult {
  try {
    validateJsonObject(value, 'external adapter response');
    if (!object(value)) throw new Error('Expected an object');
    if (operation === 'probe') {
      if (value.backend !== id || !['adapterVersion', 'fingerprint'].every(key => typeof value[key] === 'string' && (value[key] as string).trim()) ||
          typeof value.cacheEligible !== 'boolean' || !object(value.evidence) || value.cacheReason !== undefined && typeof value.cacheReason !== 'string') {
        throw new Error('Expected matching backend, adapterVersion, fingerprint, cacheEligible and evidence');
      }
    } else {
      responseProtocol(value.response, id);
      if (!object(value.evidence) || !Array.isArray(value.checks) || !value.checks.every(check => object(check) &&
          ['subject', 'kind', 'detail'].every(key => typeof check[key] === 'string') && ['pass', 'fail', 'not-measured'].includes(check.status as string))) {
        throw new Error('Expected checks with subject/kind/status/detail and JSON evidence');
      }
    }
  } catch (error) { throw new ArtworkError('EXTERNAL_ADAPTER_RESPONSE', (error as Error).message); }
}

/** Only this child process imports the explicitly selected trusted local extension. */
export async function main(requestPath: string, responsePath: string): Promise<void> {
  const controller = new AbortController();
  const abort = () => controller.abort();
  process.on('SIGTERM', abort);
  process.on('SIGINT', abort);
  try {
    const request = JSON.parse(await readFile(requestPath, 'utf8')) as {
      id: string; modulePath: string; moduleSha256: string; operation: 'probe' | 'run';
      payload: { host: HostConfig; project: LoadedProject } | Omit<AdapterContext, 'signal'>;
    };
    if (!['probe', 'run'].includes(request.operation) || typeof request.id !== 'string' || typeof request.modulePath !== 'string') {
      throw new ArtworkError('EXTERNAL_ADAPTER_CONTRACT', 'Invalid adapter host operation request');
    }
    const digest = createHash('sha256').update(await readFile(request.modulePath)).digest('hex');
    if (digest !== request.moduleSha256) throw new ArtworkError('EXTERNAL_ADAPTER_CHANGED', 'Adapter module changed before import');
    let adapter: BackendAdapter;
    try { adapter = (await import(pathToFileURL(request.modulePath).href)).default as BackendAdapter; }
    catch (error) { throw new ArtworkError('EXTERNAL_ADAPTER_IMPORT', `Cannot import selected adapter: ${diagnostic(error)}`); }
    if (!object(adapter) || typeof adapter.id !== 'string' || typeof adapter.probe !== 'function' || typeof adapter.run !== 'function') {
      throw new ArtworkError('EXTERNAL_ADAPTER_CONTRACT', 'Default export must provide id, probe and run');
    }
    if (adapter.id !== request.id) throw new ArtworkError('EXTERNAL_ADAPTER_ID', `Selected ID ${request.id} differs from exported ID ${adapter.id}`);
    let value: EnvironmentInfo | AdapterResult;
    if (request.operation === 'probe') {
      const payload = request.payload as { host: HostConfig; project: LoadedProject };
      value = await adapter.probe(payload.host, payload.project);
    } else value = await adapter.run({ ...request.payload as Omit<AdapterContext, 'signal'>, signal: controller.signal });
    validateResult(value, request.operation, request.id);
    await writeFile(responsePath, JSON.stringify({ ok: true, value }));
  } catch (error) {
    await writeFile(responsePath, JSON.stringify({ ok: false, error: {
      code: error instanceof ArtworkError ? error.code : 'EXTERNAL_ADAPTER_FAILED', message: diagnostic(error),
    } }));
  } finally {
    process.removeListener('SIGTERM', abort);
    process.removeListener('SIGINT', abort);
  }
}

if (process.argv[1] && await realpath(process.argv[1]).catch(() => null) === await realpath(fileURLToPath(import.meta.url))) {
  await main(process.argv[2], process.argv[3]);
}
