import { createHash } from 'node:crypto';
import { appendFile, mkdir, mkdtemp, readFile, realpath, rm, stat, writeFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import type { AdapterContext, AdapterResult, BackendAdapter, EnvironmentInfo, HostConfig } from '../contract.js';
import { runCommand } from '../environments/command.js';
import { ArtworkError } from '../errors.js';
import { resolveInside } from '../paths.js';
import { declaredProjectFiles, normalizedJson } from '../snapshot.js';

interface ModuleIdentity { modulePath: string; moduleSha256: string }
async function moduleIdentity(file: string): Promise<ModuleIdentity> {
  try {
    const modulePath = await realpath(file);
    if (!(await stat(modulePath)).isFile()) throw new Error('Expected a regular ESM module file');
    return { modulePath, moduleSha256: createHash('sha256').update(await readFile(modulePath)).digest('hex') };
  } catch (error) { throw new ArtworkError('EXTERNAL_ADAPTER_MODULE', `Cannot read selected adapter module ${file}: ${(error as Error).message}`); }
}

/** Constructing a proxy never reads or imports extension code. */
export function createExternalAdapter(id: string, moduleFile: string): BackendAdapter {
  type Probe = ModuleIdentity & { declaredRelative?: string; probeLogPath: string; hostSignature: string };
  const probes = new Map<string, Probe>();
  function selectedProbe(context: AdapterContext): Probe | undefined {
    if (context.environment) {
      const evidence = context.environment.evidence.externalAdapter;
      const log = evidence && typeof evidence === 'object' && !Array.isArray(evidence) ? evidence.probeLogPath : undefined;
      const probed = typeof log === 'string' ? probes.get(log) : undefined;
      if (!probed || context.environment.backend !== id) throw new ArtworkError('EXTERNAL_ADAPTER_CONTEXT',
        'Pass context.environment returned by this adapter proxy probe for the selected node');
      return probed;
    }
    const candidates = [...probes.values()].filter(probe => probe.hostSignature === normalizedJson(context.host));
    if (candidates.length > 1) throw new ArtworkError('EXTERNAL_ADAPTER_CONTEXT',
      'Pass context.environment returned by the selected probe; multiple equal-host probes are ambiguous');
    return candidates[0];
  }
  const hostFile = fileURLToPath(new URL(`./external-host${import.meta.url.endsWith('.ts') ? '.ts' : '.js'}`, import.meta.url));
  const loader = hostFile.endsWith('.ts') ? ['--import', pathToFileURL(createRequire(import.meta.url).resolve('tsx')).href] : [];
  async function operation<T>(identity: ModuleIdentity, operation: 'probe' | 'run', payload: unknown, directory: string, host: HostConfig, signal?: AbortSignal): Promise<T> {
    const requestPath = path.join(directory, `adapter-${operation}-request.json`);
    const responsePath = path.join(directory, `adapter-${operation}-response.json`);
    const logPath = path.join(directory, 'adapter-host.log');
    await rm(responsePath, { force: true });
    await writeFile(requestPath, normalizedJson({ operation, id, ...identity, payload }));
    try {
      await runCommand({ executable: process.execPath, args: [...loader, hostFile, requestPath, responsePath],
        cwd: directory, logPath, timeoutMs: host.timeoutMs ?? 60_000, signal, maxCaptureBytes: 0 });
    } catch (error) {
      const code = error instanceof ArtworkError ? error.code : '';
      const mapped = code === 'ENVIRONMENT_TIMEOUT' ? 'EXTERNAL_ADAPTER_TIMEOUT' : code === 'ENVIRONMENT_ABORTED' ? 'EXTERNAL_ADAPTER_ABORTED' : 'EXTERNAL_ADAPTER_EXIT';
      throw new ArtworkError(mapped, (error as Error).message);
    }
    let envelope;
    try { envelope = JSON.parse(await readFile(responsePath, 'utf8')); }
    catch (error) { throw new ArtworkError('EXTERNAL_ADAPTER_RESPONSE', `Cannot read adapter ${operation} response; log: ${logPath}: ${(error as Error).message}`); }
    if (envelope?.ok === false && typeof envelope.error?.code === 'string' && typeof envelope.error?.message === 'string') {
      throw new ArtworkError(envelope.error.code, `${envelope.error.message}; log: ${logPath}`);
    }
    if (envelope?.ok !== true || !Object.hasOwn(envelope, 'value')) throw new ArtworkError('EXTERNAL_ADAPTER_RESPONSE', `Invalid adapter host response; log: ${logPath}`);
    return envelope.value as T; // The host validates before serializing.
  }
  return {
    id,
    async probe(host, project) {
      const identity = await moduleIdentity(path.resolve(project.root, moduleFile));
      const staging = path.join(project.root, 'generated/adapter-hosts');
      await mkdir(staging, { recursive: true });
      // Existing generated links must not redirect retained operation files outside the artwork.
      await resolveInside(project.root, 'generated/adapter-hosts/ownership-check', false);
      const directory = await mkdtemp(path.join(staging, 'probe-'));
      const probeLogPath = path.join(directory, 'adapter-host.log');
      const environment = await operation<EnvironmentInfo>(identity, 'probe', { host, project }, directory, host);
      const relative = path.relative(project.root, identity.modulePath).split(path.sep).join('/');
      const declaredRelative = declaredProjectFiles(project).includes(relative) ? relative : undefined;
      probes.set(probeLogPath, { ...identity, declaredRelative, probeLogPath, hostSignature: normalizedJson(host) });
      return { ...environment, cacheEligible: false, cacheReason: 'External adapter dependency graph is not attested',
        evidence: { ...environment.evidence, externalAdapter: { ...identity, probeLogPath } },
        fingerprint: createHash('sha256').update(normalizedJson({ proxyVersion: '1', fingerprint: environment.fingerprint, ...identity })).digest('hex') };
    },
    async run(context: AdapterContext): Promise<AdapterResult> {
      await mkdir(context.workDir, { recursive: true });
      const logPath = path.join(context.workDir, 'adapter-host.log');
      let probed: Probe | undefined;
      try {
        // Use this node's actual environment, including legacy probe reuse.
        // Equal host settings cannot identify an independently bound probe.
        probed = selectedProbe(context);
        // Declared artwork modules execute from the captured source tree. Tool modules
        // remain separately provided runtime prerequisites and are never copied implicitly.
        const file = probed?.declaredRelative ? await resolveInside(context.projectRoot, probed.declaredRelative, true) :
          probed?.modulePath ?? path.resolve(context.projectRoot, moduleFile);
        const identity = await moduleIdentity(file);
        if (probed && identity.moduleSha256 !== probed.moduleSha256) throw new ArtworkError('EXTERNAL_ADAPTER_CHANGED', 'Adapter module changed after its environment probe');
        const { signal, ...serialized } = context;
        const result = await operation<AdapterResult>(identity, 'run', serialized, context.workDir, context.host, signal);
        return { ...result, evidence: { ...result.evidence, externalAdapter: { ...identity, hostLogPath: logPath,
          ...(probed ? { probeLogPath: probed.probeLogPath } : {}) } } };
      } finally {
        // Extension-owned native workers may truncate this file on startup. Append
        // only after they have returned, using a different file for host stdout/stderr.
        await appendFile(path.join(context.workDir, 'worker.log'), `\nExternal adapter host log: ${logPath}${probed ? `\nExternal adapter probe log: ${probed.probeLogPath}` : ''}\n`);
      }
    },
  };
}
