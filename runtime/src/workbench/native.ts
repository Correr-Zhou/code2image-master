import { spawn } from "node:child_process";
import { open } from "node:fs/promises";
import path from "node:path";
import { ArtworkError } from "../errors.js";
import { prepareProfileFile } from "../environments/prepare.js";
import type { HostOptions, Renderer } from "./model.js";
export async function programHost(
  root: string,
  renderer: Renderer,
  host: HostOptions,
  signal?: AbortSignal,
): Promise<{ host: HostOptions; dependencyRoot?: string }> {
  if (renderer.kind !== "native" || !renderer.environment) return { host };
  const prepared = await prepareProfileFile(
    path.join(root, renderer.environment.file),
    renderer.environment.profile,
    { host, cacheRoot: host.cacheRoot, allowLarge: host.allowLarge, signal },
  );
  if (prepared.status !== "ready")
    throw new ArtworkError(
      "WB_PREREQUISITE",
      "Declared native environment is not ready",
    );
  const binding = prepared.bindings.standalone;
  return {
    host: { ...host, ...binding.host },
    dependencyRoot: binding.dependencyRoot,
  };
}
export function executable(program: string, host: HostOptions): string {
  return (
    host.programs?.[program] ??
    (program === "node"
      ? (host.node ?? process.execPath)
      : program === "python" || program === "python3"
        ? (host.python ?? process.env.CODE2IMAGE_PYTHON ?? "python3")
        : program)
  );
}
export async function runCommand(
  program: string,
  args: string[],
  cwd: string,
  logPath: string,
  host: HostOptions,
  signal?: AbortSignal,
): Promise<void> {
  if (signal?.aborted)
    throw new ArtworkError("WORKER_ABORTED", "Run cancelled before execution");
  const log = await open(logPath, "w", 0o600);
  try {
    await new Promise<void>((resolve, reject) => {
      const child = spawn(executable(program, host), args, {
        cwd,
        shell: false,
        detached: process.platform !== "win32",
        stdio: ["ignore", log.fd, log.fd],
      });
      let reason: string | undefined,
        settled = false;
      const kill = () => {
        try {
          if (process.platform !== "win32" && child.pid)
            process.kill(-child.pid, "SIGKILL");
          else child.kill("SIGKILL");
        } catch (e) {
          if ((e as NodeJS.ErrnoException).code !== "ESRCH") throw e;
        }
      };
      const abort = () => {
        reason = "WORKER_ABORTED";
        kill();
      };
      signal?.addEventListener("abort", abort, { once: true });
      const timeout = setTimeout(() => {
        reason = "WORKER_TIMEOUT";
        kill();
      }, host.timeoutMs ?? 60000);
      const done = (error?: Error) => {
        if (settled) return;
        settled = true;
        clearTimeout(timeout);
        signal?.removeEventListener("abort", abort);
        kill();
        error ? reject(error) : resolve();
      };
      child.once("error", (e) =>
        done(new ArtworkError("WB_PREREQUISITE", e.message)),
      );
      child.once("close", (code) =>
        done(
          reason
            ? new ArtworkError(reason, "Drawing cancelled or timed out")
            : code === 0
              ? undefined
              : new ArtworkError(
                  "WB_RENDER_FAILED",
                  `Drawing exited with code ${code}; see its execution log`,
                ),
        ),
      );
      if (signal?.aborted) abort();
    });
  } finally {
    await log.close();
  }
}
