import type { BackendAdapter } from '../contract.js';
import { entryPath, probeEnvironment, runWorker } from './process.js';

const adapterVersion = '1';
const probe = `console.log(JSON.stringify({ executable: process.execPath, version: process.versions.node, platform: process.platform, arch: process.arch, versions: process.versions }));`;

export function createNodeAdapter(): BackendAdapter {
  return {
    id: 'node',
    probe: (host, project) => probeEnvironment('node', adapterVersion, host.node ?? process.execPath, ['-e', probe], host, project),
    async run(context) {
      const response = await runWorker(context.host.node ?? process.execPath,
        [await entryPath(context), context.requestPath, context.responsePath], context);
      return { response, checks: [], evidence: {} };
    },
  };
}
