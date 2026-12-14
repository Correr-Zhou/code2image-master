import { spawn } from 'node:child_process';
import { createWriteStream } from 'node:fs';
import { mkdir, readFile, readdir } from 'node:fs/promises';
import path from 'node:path';
import { finished } from 'node:stream/promises';
import { ArtworkError } from '../errors.js';
async function linuxGroupExited(group) {
    const names = (await readdir('/proc')).filter(name => /^\d+$/.test(name));
    const members = await Promise.all(names.map(async (name) => {
        try {
            const contents = await readFile(`/proc/${name}/stat`, 'utf8');
            const fields = contents.slice(contents.lastIndexOf(')') + 2).split(' ');
            return Number(fields[2]) === group ? fields[0] : undefined;
        }
        catch {
            return undefined;
        } // Processes can disappear during the snapshot.
    }));
    const states = members.filter((state) => state !== undefined);
    // Zombies/exited tasks have no activity left; waiting for init to reap them is unnecessary.
    return states.length > 0 && states.every(state => ['Z', 'X', 'x'].includes(state));
}
export async function runCommand(options) {
    const started = Date.now();
    const limit = options.maxCaptureBytes ?? 64 * 1024;
    if (!Number.isSafeInteger(limit) || limit < 0 || !Number.isFinite(options.timeoutMs) || options.timeoutMs <= 0) {
        throw new ArtworkError('ENVIRONMENT_OPTIONS', 'Capture limit must be nonnegative and timeout positive');
    }
    const failure = (code, detail) => new ArtworkError(code, `${detail}${options.logPath ? `; log: ${options.logPath}` : ''}`);
    if (options.signal?.aborted)
        throw failure('ENVIRONMENT_ABORTED', 'Command aborted before starting');
    if (options.logPath)
        await mkdir(path.dirname(options.logPath), { recursive: true });
    const log = options.logPath ? createWriteStream(options.logPath, { flags: 'a' }) : undefined;
    // Attach the rejection handler before writes can emit an error.
    const flushed = log ? finished(log) : Promise.resolve();
    void flushed.catch(() => { });
    const chunks = [];
    let captured = 0;
    let stderrBytes = 0;
    const diagnostics = [];
    let commandError;
    let killTimer;
    let escalation;
    const child = spawn(options.executable, options.args, { cwd: options.cwd, env: options.env,
        shell: false, detached: process.platform !== 'win32', stdio: ['ignore', 'pipe', 'pipe'] });
    const kill = (signal) => {
        try {
            if (process.platform !== 'win32' && child.pid)
                process.kill(-child.pid, signal);
            else
                child.kill(signal);
        }
        catch { /* Already closed. */ }
    };
    const stop = (code, message) => {
        if (commandError)
            return;
        commandError = failure(code, message);
        kill('SIGTERM');
        // The leader can close while a same-group descendant with ignored stdio survives TERM.
        // Keep ownership until group escalation has run, independent of the leader's close event.
        escalation = new Promise((resolve, reject) => {
            killTimer = setTimeout(() => {
                kill('SIGKILL');
                // Signal delivery can precede actual descendant exit. Retain ownership until
                // the group disappears, with a bounded failure if termination cannot be confirmed.
                const terminated = async () => {
                    if (process.platform === 'win32' || !child.pid)
                        return;
                    const deadline = Date.now() + 1000;
                    while (true) {
                        try {
                            process.kill(-child.pid, 0);
                        }
                        catch (error) {
                            if (error.code === 'ESRCH')
                                return;
                            throw failure('ENVIRONMENT_TERMINATION_FAILED', 'Cannot verify owned process-group termination');
                        }
                        if (process.platform === 'linux' && await linuxGroupExited(child.pid))
                            return;
                        if (Date.now() >= deadline)
                            throw failure('ENVIRONMENT_TERMINATION_FAILED', 'Owned process group remains after SIGKILL');
                        await new Promise(done => setTimeout(done, 10));
                    }
                };
                void terminated().then(resolve, reject);
            }, 500);
        });
        void escalation.catch(() => { });
    };
    const abort = () => stop('ENVIRONMENT_ABORTED', 'Command aborted');
    const timer = setTimeout(() => stop('ENVIRONMENT_TIMEOUT', `Command timed out after ${options.timeoutMs}ms`), options.timeoutMs);
    options.signal?.addEventListener('abort', abort, { once: true });
    if (options.signal?.aborted)
        abort();
    log?.on('error', () => { child.stdout.resume(); child.stderr.resume(); stop('ENVIRONMENT_LOG_FAILED', 'Cannot write command log'); });
    for (const [stream, stdout] of [[child.stdout, true], [child.stderr, false]]) {
        stream.on('data', (data) => {
            const count = stdout ? captured : stderrBytes;
            if (count < limit) {
                const piece = data.subarray(0, limit - count);
                (stdout ? chunks : diagnostics).push(piece);
                if (stdout)
                    captured += piece.length;
                else
                    stderrBytes += piece.length;
            }
            if (log && !log.destroyed && !log.write(data)) {
                stream.pause();
                log.once('drain', () => stream.resume());
            }
        });
    }
    try {
        const exit = await new Promise(resolve => {
            child.once('error', () => { commandError ??= failure('ENVIRONMENT_COMMAND_FAILED', 'Cannot start selected executable'); });
            child.once('close', code => resolve(code));
        });
        log?.end();
        try {
            await flushed;
        }
        catch {
            commandError ??= failure('ENVIRONMENT_LOG_FAILED', 'Cannot flush command log');
        }
        await escalation;
        if (commandError)
            throw commandError;
        if (exit !== 0)
            throw failure('ENVIRONMENT_COMMAND_FAILED', `Command exited with ${exit === null ? 'a signal' : `status ${exit}`}`);
        // Replacement characters can expand malformed/truncated UTF-8. Bound the returned encoding too.
        const encoded = Buffer.from(Buffer.concat(chunks).toString('utf8')).subarray(0, limit);
        const stdout = new TextDecoder().decode(encoded, { stream: true });
        return { stdout, elapsedMs: Date.now() - started };
    }
    finally {
        clearTimeout(timer);
        if (killTimer)
            clearTimeout(killTimer);
        options.signal?.removeEventListener('abort', abort);
        if (log && !log.writableEnded)
            log.end();
    }
}
