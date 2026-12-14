import { readFile } from 'node:fs/promises';
import path from 'node:path';
import type { PreparationOptions } from './contract.js';
import { commandContext, nodeIdentity, pythonIdentity } from './identity.js';
import { runCommand } from './command.js';

/** Local execution evidence, intentionally separate from portable EnvironmentFileV1. */
export interface BundleReceiptV1 {
  schemaVersion: 1;
  kind: 'code2image-conda-bundle';
  status: 'ready';
  prefix: string;
  paths: { python: string; node: string; npm: string; browser: string; dependencyRoot: string; runtime?: string };
  versions: { python: string; node: string; npm: string; browser: string };
  declarations: Record<string, string>;
  provenance: Record<string, unknown>;
  checks: Record<string, unknown>;
}
/** A hint is a candidate, never an override or a reason to mutate its environment. */
export async function discoverBundle(kind: 'python' | 'node' | 'browser', root: string, options: PreparationOptions): Promise<BundleReceiptV1 | undefined> {
  if (options.isolated || (kind === 'python' && (options.host.python !== undefined || process.env.CODE2IMAGE_PYTHON !== undefined)) ||
      (kind === 'node' && options.host.node !== undefined) || (kind === 'browser' && (options.host.browser !== undefined || process.env.CODE2IMAGE_BROWSER !== undefined))) return undefined;
  const hint=process.env.CODE2IMAGE_BUNDLE;
  if (!hint) return undefined;
  try {
    const value=JSON.parse(await readFile(hint,'utf8')) as BundleReceiptV1;
    if (value.schemaVersion!==1 || value.kind!=='code2image-conda-bundle' || value.status!=='ready' || !path.isAbsolute(value.prefix) ||
        !value.paths || !value.versions || !value.declarations || !value.provenance || !value.checks) return undefined;
    for (const key of ['python','node','npm','browser','dependencyRoot'] as const) {
      if (typeof value.paths[key]!=='string' || !path.isAbsolute(value.paths[key])) return undefined;
    }
    for (const key of ['python','node','npm','browser'] as const) if(typeof value.versions[key]!=='string' || !value.versions[key]) return undefined;
    if (kind==='python') {
      if ((await pythonIdentity(value.paths.python,options,root)).version!==value.versions.python) return undefined;
    } else {
      if ((await nodeIdentity({...options,host:{...options.host,node:value.paths.node}},root)).version!==value.versions.node) return undefined;
      if (kind==='node') {
        const version=(await runCommand({...commandContext(options,root),executable:value.paths.node,args:[value.paths.npm,'--version','--logs-max=0']})).stdout.trim();
        if(version!==value.versions.npm) return undefined;
      } else {
        const version=(await runCommand({...commandContext(options,root),executable:value.paths.browser,args:['--version']})).stdout.trim();
        if(version!==value.versions.browser) return undefined;
      }
    }
    return value;
  } catch (error) { if(options.signal?.aborted) throw error; return undefined; }
}
export function bundleEvidence(bundle: BundleReceiptV1) {
  return { existingEnvironment:'bundle', bundlePrefix:bundle.prefix, bundleSchemaVersion:1 };
}
