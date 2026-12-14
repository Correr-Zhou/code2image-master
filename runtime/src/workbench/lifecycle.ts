import { spawn } from "node:child_process";
import { open } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import path from "node:path";
import { json, withLock } from "./io.js";
import { loadManifest } from "./manifest.js";
import type { ServerHandle } from "./server.js";
import { ArtworkError } from "../errors.js";
export interface Session {
  origin: string;
  token: string;
  artworkId: string;
  pid: number;
  locale: string;
  root: string;
}
export async function activeSession(root: string): Promise<Session | null> {
  const session = await json<Session | null>(
    root,
    ".workbench/session.json",
    null,
  );
  if (!session) return null;
  const m = await loadManifest(root);
  if (
    session.artworkId !== m.id ||
    session.root !== path.resolve(root) ||
    !/^http:\/\/127\.0\.0\.1:\d+$/.test(session.origin) ||
    !Number.isInteger(session.pid)
  )
    return null;
  try {
    const response = await fetch(session.origin + "/api/status", {
      headers: { Authorization: "Bearer " + session.token },
      signal: AbortSignal.timeout(1500),
    });
    if (!response.ok) return null;
    const data = (await response.json()) as {
      artworkId: string;
      pid: number;
      root: string;
    };
    return data.artworkId === m.id &&
      data.pid === session.pid &&
      data.root === path.resolve(root)
      ? session
      : null;
  } catch {
    return null;
  }
}
export async function openSession(
  root: string,
  args: string[],
): Promise<Session> {
  return withLock(
    root,
    "launch",
    async () => {
      const existing = await activeSession(root);
      if (existing) return existing;
      const logfile = await open(
        path.join(root, ".workbench", "serve.log"),
        "a",
        0o600,
      );
      try {
        return await new Promise<Session>((resolve, reject) => {
          const child = spawn(
            process.execPath,
            [
              fileURLToPath(new URL("../../dist/cli.js", import.meta.url)),
              "workbench",
              "serve",
              root,
              ...args,
            ],
            {
              cwd: root,
              detached: process.platform !== "win32",
              stdio: ["ignore", logfile.fd, logfile.fd, "ipc"],
            },
          );
          let settled = false;
          const timer = setTimeout(
            () =>
              finish(
                new ArtworkError(
                  "WB_PREREQUISITE",
                  "Workbench did not become ready; inspect .workbench/serve.log",
                ),
              ),
            15000,
          );
          function finish(error?: Error, value?: Session) {
            if (settled) return;
            settled = true;
            clearTimeout(timer);
            if (error) {
              try {
                if (child.pid && process.platform !== "win32")
                  process.kill(-child.pid, "SIGKILL");
                else child.kill("SIGKILL");
              } catch {}
              reject(error);
            } else {
              child.disconnect();
              child.unref();
              resolve(value!);
            }
          }
          child.once("error", (e) => finish(e));
          child.once("exit", () =>
            finish(
              new ArtworkError(
                "WB_PREREQUISITE",
                "Workbench startup failed; inspect .workbench/serve.log",
              ),
            ),
          );
          child.once("message", (message) => {
            const data = message as { kind: string; session: Session };
            if (data.kind === "ready") finish(undefined, data.session);
            else
              finish(
                new ArtworkError("WB_PREREQUISITE", "Invalid ready handshake"),
              );
          });
        });
      } finally {
        await logfile.close();
      }
    },
    false,
  );
}
export async function stopSession(root: string): Promise<boolean> {
  const s = await activeSession(root);
  if (!s) return false;
  const response = await fetch(s.origin + "/api/shutdown", {
    method: "POST",
    headers: { Authorization: "Bearer " + s.token },
  });
  if (!response.ok)
    throw new ArtworkError("WB_FAILED", "Workbench could not stop");
  return true;
}
