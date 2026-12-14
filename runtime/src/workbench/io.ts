import { createHash, randomUUID } from "node:crypto";
import {
  mkdir,
  readFile,
  rename,
  rm,
  writeFile,
  realpath,
  stat,
} from "node:fs/promises";
import path from "node:path";
import { resolveInside } from "../paths.js";
import { normalizedJson } from "../snapshot.js";
import { ArtworkError } from "../errors.js";
export const hash = (value: Uint8Array | string): string =>
  createHash("sha256").update(value).digest("hex");
export const digest = (value: unknown): string => hash(normalizedJson(value));
export function validId(id: string): string {
  if (
    !/^[A-Za-z0-9_-]{1,160}$/.test(id) ||
    ["__proto__", "constructor", "prototype"].includes(id)
  )
    throw new ArtworkError("WB_INVALID", "Invalid identifier");
  return id;
}
export async function directory(
  root: string,
  relative: string,
): Promise<string> {
  const target = await resolveInside(root, relative + "/placeholder", false);
  await mkdir(path.dirname(target), { recursive: true });
  const canonical = await realpath(path.dirname(target)),
    base = await realpath(root);
  const difference = path.relative(base, canonical);
  if (difference.startsWith("..") || path.isAbsolute(difference))
    throw new ArtworkError("INVALID_PATH", "Directory outside artwork");
  return path.dirname(target);
}
export async function json<T>(
  root: string,
  relative: string,
  fallback?: T,
): Promise<T> {
  const file = await resolveInside(root, relative, false);
  try {
    return JSON.parse(await readFile(file, "utf8")) as T;
  } catch (e) {
    if (
      (e as NodeJS.ErrnoException).code === "ENOENT" &&
      fallback !== undefined
    )
      return fallback;
    throw e;
  }
}
export async function atomic(
  root: string,
  relative: string,
  value: unknown,
): Promise<void> {
  const target = await resolveInside(root, relative, false);
  await directory(
    root,
    path.posix.dirname(relative) === "."
      ? ".workbench"
      : path.posix.dirname(relative),
  );
  const temp = await resolveInside(
    root,
    relative + "." + randomUUID() + ".tmp",
    false,
  );
  try {
    await writeFile(temp, normalizedJson(value), { flag: "wx", mode: 0o600 });
    await rename(temp, target);
  } finally {
    await rm(temp, { force: true });
  }
}
export async function lock(
  root: string,
  name: string,
  wait = true,
): Promise<() => Promise<void>> {
  const dir = await directory(root, ".workbench/locks"),
    file = path.join(dir, validId(name) + ".lock");
  const token = randomUUID();
  const deadline = Date.now() + (wait ? 10000 : 0);
  for (;;) {
    try {
      await mkdir(file);
      break;
    } catch (e) {
      if ((e as NodeJS.ErrnoException).code !== "EEXIST") throw e;
      if (Date.now() >= deadline)
        throw new ArtworkError("WB_BUSY", "Artwork operation already running");
      await new Promise((r) => setTimeout(r, 15));
    }
  }
  try {
    await writeFile(
      path.join(file, "owner.json"),
      JSON.stringify({
        token,
        pid: process.pid,
        startedAt: new Date().toISOString(),
      }),
      { mode: 0o600 },
    );
  } catch (e) {
    await rm(file, { recursive: true, force: true });
    throw e;
  }
  return async () => {
    const owner = JSON.parse(
      await readFile(path.join(file, "owner.json"), "utf8"),
    );
    if (owner.token === token) await rm(file, { recursive: true });
  };
}
export async function withLock<T>(
  root: string,
  name: string,
  body: () => Promise<T>,
  wait = true,
): Promise<T> {
  const release = await lock(root, name, wait);
  try {
    return await body();
  } finally {
    await release();
  }
}
export async function subroot(root: string, relative: string): Promise<string> {
  if (relative === ".") return realpath(root);
  const target = await directory(root, relative);
  if (!(await stat(target)).isDirectory())
    throw new ArtworkError("WB_INVALID", "Invalid source directory");
  return target;
}
