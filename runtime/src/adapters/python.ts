import type { BackendAdapter, HostConfig } from '../contract.js';
import { entryPath, probeEnvironment, runWorker } from './process.js';

const adapterVersion = '1';
const probe = `import json, sys, platform, zlib
print(json.dumps({'executable': sys.executable, 'version': platform.python_version(), 'platform': sys.platform, 'arch': platform.machine(), 'zlibRuntimeVersion': zlib.ZLIB_RUNTIME_VERSION, 'zlibVersion': zlib.ZLIB_VERSION}))`;

function executable(host: HostConfig): string {
  return host.python ?? process.env.CODE2IMAGE_PYTHON ?? 'python3';
}

export function createPythonAdapter(): BackendAdapter {
  return {
    id: 'python',
    probe: (host, project) => probeEnvironment('python', adapterVersion, executable(host), ['-c', probe], host, project),
    async run(context) {
      const response = await runWorker(executable(context.host),
        [await entryPath(context), context.requestPath, context.responsePath], context);
      return { response, checks: [], evidence: {} };
    },
  };
}
