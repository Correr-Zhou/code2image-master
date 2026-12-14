#!/usr/bin/env node
import { spawn } from 'node:child_process';
import { existsSync, realpathSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const repository = path.dirname(path.dirname(realpathSync(fileURLToPath(import.meta.url))));
const runtime = path.join(repository, 'runtime');
const cli = path.join(runtime, 'dist/cli.js');

if (!existsSync(cli)) {
  const quoted = `'${runtime.replaceAll("'", "'\"'\"'")}'`;
  console.error(`Matching local runtime is not built. With Node.js 22+ and npm, run:\nnpm --prefix ${quoted} ci\nnpm --prefix ${quoted} run build`);
  process.exitCode = 2;
} else {
  const child = spawn(process.execPath, [cli, ...process.argv.slice(2)], { stdio: 'inherit' });
  const interrupt = () => child.kill('SIGINT');
  const terminate = () => child.kill('SIGTERM');
  process.on('SIGINT', interrupt);
  process.on('SIGTERM', terminate);
  child.on('error', (error) => {
    console.error(`Unable to launch matching local runtime: ${error.message}`);
    process.exitCode = 1;
  });
  child.on('close', (code, signal) => {
    process.removeListener('SIGINT', interrupt);
    process.removeListener('SIGTERM', terminate);
    if (signal) process.kill(process.pid, signal);
    else process.exitCode = code ?? 1;
  });
}
