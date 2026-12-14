import { createHash } from 'node:crypto';
import { access, readFile, realpath } from 'node:fs/promises';
import { constants } from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import type { HostConfig, JsonObject } from '../contract.js';
import type { PreparationOptions } from './contract.js';
import { runCommand } from './command.js';
import { ArtworkError } from '../errors.js';

export interface ProviderValue { host: HostConfig; dependencyRoot: string; evidence: JsonObject; hasThirdPartyDependencies: boolean }
export interface ProviderPlan {
  id: string;
  evidence: JsonObject;
  explicit: boolean;
  largeAction?: JsonObject;
  existing?: () => Promise<ProviderValue | undefined>;
  probe(entry: string): Promise<ProviderValue>;
  install(entry: string, logPath: string): Promise<void>;
}

export function digest(...inputs: (string | Buffer)[]): string {
  const hash = createHash('sha256');
  for (const input of inputs) { const bytes = Buffer.from(input); hash.update(String(bytes.length) + ':'); hash.update(bytes); }
  return hash.digest('hex');
}
export function environmentIdentity(declarations: Buffer[], evidence: JsonObject, sourceDigest: string): string {
  return digest('code2image-environment-provider-v1', process.platform, process.arch, JSON.stringify(evidence), sourceDigest, ...declarations);
}
export async function sourceSettings(kind: 'npm' | 'python', root: string, extra = '', extraFiles: (string | undefined)[] = []): Promise<string> {
  const settings = Object.entries(process.env).filter(([key]) => kind === 'npm' ? /^npm_config_/i.test(key) : /^PIP_/i.test(key)).sort(([a], [b]) => a.localeCompare(b));
  const files = kind === 'npm' ? [path.join(root, '.npmrc'), path.join(os.homedir(), '.npmrc'), process.env.npm_config_userconfig, process.env.NPM_CONFIG_USERCONFIG] :
    [process.env.PIP_CONFIG_FILE];
  const contents: Buffer[] = [];
  for (const file of [...files, ...extraFiles]) if (file) { try { contents.push(await readFile(file)); } catch (error) { if ((error as NodeJS.ErrnoException).code !== 'ENOENT') throw error; } }
  const substitutions: Record<string, string | null> = Object.create(null);
  if (kind === 'npm') for (const contentsOfFile of contents) {
    // Match npm's unescaped ${NAME}/${NAME?} interpolation inputs, without running
    // npm config commands or publishing the expanded source/credential values.
    for (const match of contentsOfFile.toString('utf8').matchAll(/(?<!\\)(\\*)\$\{([^${}?]+)(\?)?\}/g)) {
      if (match[1].length % 2 === 0) substitutions[match[2]] = process.env[match[2]] ?? null;
    }
  }
  return kind === 'npm' ? digest(JSON.stringify(settings), JSON.stringify(substitutions), extra, ...contents) :
    digest(JSON.stringify(settings), extra, ...contents);
}
export async function findExecutable(selected: string): Promise<string> {
  const candidates = selected.includes(path.sep) ? [path.resolve(selected)] : (process.env.PATH ?? '').split(path.delimiter).map(dir => path.join(dir, selected));
  for (const candidate of candidates) { try { await access(candidate, constants.X_OK); return path.resolve(candidate); } catch {} }
  throw new ArtworkError('ENVIRONMENT_UNAVAILABLE', 'Selected interpreter or package manager is unavailable');
}
export function commandContext(options: PreparationOptions, cwd: string) {
  return { cwd, timeoutMs: options.host.timeoutMs ?? 60_000, signal: options.signal };
}
export async function nodeIdentity(options: PreparationOptions, root: string) {
  const executable = await findExecutable(options.host.node ?? process.execPath);
  const result = await runCommand({ ...commandContext(options, root), executable, args: ['-p', 'JSON.stringify({version:process.versions.node,executable:process.execPath})'] });
  const actual = JSON.parse(result.stdout) as { version: string; executable: string };
  if (Number(actual.version.split('.')[0]) < 22) throw new ArtworkError('ENVIRONMENT_UNAVAILABLE', 'Node 22 or later is required');
  return { executable, version: actual.version, resolvedExecutable: await realpath(actual.executable) };
}
export async function pythonIdentity(selected: string, options: PreparationOptions, root: string) {
  // Never realpath a venv entry: sys.executable must preserve its venv prefix.
  const executable = await findExecutable(selected);
  const result = await runCommand({ ...commandContext(options, root), executable, args: ['-B', '-c', 'import sys,json;print(json.dumps({"version":list(sys.version_info[:3]),"executable":sys.executable,"prefix":sys.prefix,"basePrefix":sys.base_prefix}))'] });
  const actual = JSON.parse(result.stdout) as { version: number[]; executable: string; prefix: string; basePrefix: string };
  if (actual.version[0] !== 3 || actual.version[1] < 10) throw new ArtworkError('ENVIRONMENT_UNAVAILABLE', 'Python 3.10 or later is required');
  return { executable, version: actual.version.join('.'), prefix: actual.prefix, basePrefix: actual.basePrefix };
}
