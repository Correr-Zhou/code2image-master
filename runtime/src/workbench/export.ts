import {
  mkdir,
  mkdtemp,
  lstat,
  readFile,
  readdir,
  rename,
  rm,
  rmdir,
  writeFile,
} from "node:fs/promises";
import path from "node:path";
import type { ExportReceipt } from "./model.js";
import { storedVersion } from "./versions.js";
import { json, hash, digest, directory } from "./io.js";
import type { BaseRecord } from "./state.js";
import { assetFile } from "./assets.js";
import { resolveInside } from "../paths.js";
import { ArtworkError } from "../errors.js";
import { exportBundle } from "../export.js";
export async function exportVersion(
  root: string,
  versionId: string,
  destination: string,
  format: "png" | "source",
): Promise<ExportReceipt> {
  const record = await storedVersion(root, versionId),
    v = record.version;
  if (v.kind !== "rendered")
    throw new ArtworkError("WB_INVALID", "Export a completed rendered version");
  destination = path.resolve(destination);
  let empty = false;
  try {
    const info = await lstat(destination);
    if (
      format === "source" &&
      info.isDirectory() &&
      !info.isSymbolicLink() &&
      (await readdir(destination)).length === 0
    )
      empty = true;
    else
      throw new ArtworkError(
        "DESTINATION_EXISTS",
        "Choose a new or empty destination",
      );
  } catch (e) {
    if ((e as NodeJS.ErrnoException).code !== "ENOENT") throw e;
  }
  const image = await assetFile(root, v.image.id);
  if (format === "png") {
    await writeFile(destination, await readFile(image.file), { flag: "wx" });
    return { versionId, destination, files: [path.basename(destination)] };
  }
  if (format !== "source")
    throw new ArtworkError("WB_INVALID", "Unknown export format");
  await mkdir(path.dirname(destination), { recursive: true });
  const temp = await mkdtemp(
    path.join(path.dirname(destination), ".workbench-export-"),
  );
  try {
    const base = await json<BaseRecord>(
        root,
        `.workbench/bases/${v.baseId}/record.json`,
      ),
      manifest = structuredClone(record.manifest);
    const write = async (file: string, bytes: Buffer | string) => {
      const target = await resolveInside(temp, file, false);
      await mkdir(path.dirname(target), { recursive: true });
      await writeFile(target, bytes, { flag: "wx" });
    };
    if (base.renderer.kind === "project" && base.projectRoot && base.runId)
      await exportBundle(base.projectRoot, path.join(temp, "base"), {
        runId: base.runId,
      });
    else
      for (const [file, expected] of Object.entries(base.files)) {
        const bytes = await readFile(
          await resolveInside(
            root,
            `.workbench/bases/${base.sourceBaseId ?? base.id}/source/${file}`,
            true,
          ),
        );
        if (hash(bytes) !== expected)
          throw new ArtworkError("WB_INTEGRITY", "Historical source changed");
        await write("base/" + file, bytes);
      }
    if (base.renderer.kind === "native")
      for (const file of Object.values(base.renderer.outputs)) {
        const bytes = await readFile(
          await resolveInside(
            root,
            `.workbench/bases/${base.sourceBaseId ?? base.id}/output/${file}`,
            true,
          ),
        );
        await write("base/outputs/" + file, bytes);
      }
    const baseAssets: Record<string, string> = {};
    for (const [id, a] of Object.entries(base.assets)) {
      const file = await assetFile(root, a.id),
        relative =
          id === "base" ? "base/retained-base.png" : `assets/layers/${id}.png`;
      await write(relative, await readFile(file.file));
      baseAssets[id] = relative;
    }
    manifest.renderer =
      manifest.renderer.kind === "image"
        ? { ...manifest.renderer, path: "base/" + manifest.renderer.path }
        : {
            ...manifest.renderer,
            root: "base",
            ...(manifest.renderer.kind === "native"
              ? { initialImage: "retained-base.png" }
              : {}),
          };
    for (const f of manifest.fonts) {
      const original = record.manifest.fonts.find((v) => v.id === f.id)!;
      const paths = [
        ["file", `assets/fonts/${f.id}/font.ttf`],
        ["licenseFile", `assets/fonts/${f.id}/LICENSE`],
        ["sourceFile", `assets/fonts/${f.id}/source.json`],
      ] as const;
      for (const [key, relative] of paths) {
        const file = original[key],
          bytes = await readFile(
            await resolveInside(
              root,
              `.workbench/versions/${v.id}/resources/${file}`,
              true,
            ),
          );
        if (hash(bytes) !== record.files[file])
          throw new ArtworkError("WB_INTEGRITY", "Historical resource changed");
        await write(relative, bytes);
        f[key] = relative;
      }
    }
    for (const [id, a] of Object.entries(manifest.assets))
      if (a.kind === "native-output") {
        a.initialImage = baseAssets[id];
      } else if (a.kind === "file") {
        const original = (record.manifest.assets[id] as { path: string }).path,
          bytes = await readFile(
            await resolveInside(
              root,
              `.workbench/versions/${v.id}/resources/${original}`,
              true,
            ),
          );
        if (hash(bytes) !== record.files[original])
          throw new ArtworkError("WB_INTEGRITY", "Historical layer changed");
        const relative = `assets/files/${id}.png`;
        await write(relative, bytes);
        a.path = relative;
      }
    if (manifest.compositor.kind === "native") {
      for (const [file, expected] of Object.entries(record.compositorFiles)) {
        const bytes = await readFile(
          await resolveInside(
            root,
            `.workbench/versions/${v.id}/composition/${file}`,
            true,
          ),
        );
        if (hash(bytes) !== expected)
          throw new ArtworkError(
            "WB_INTEGRITY",
            "Historical compositor changed",
          );
        await write("composition/" + file, bytes);
      }
      manifest.compositor.root = "composition";
    }
    manifest.editsFile = "workbench.edits.json";
    await write("workbench.json", JSON.stringify(manifest, null, 2));
    await write(manifest.editsFile, JSON.stringify(record.edits, null, 2));
    await write("exports/artwork.png", await readFile(image.file));
    await write(
      "RERUN.md",
      `# Reopen and rerun\n\nThis package retains rendered version ${v.id}, its original artwork, edits, fonts and declared source.\n\n1. Prepare the Code2Image Master runtime and the included drawing dependency declarations.\n2. Run code2image workbench open . --lang en (or zh) to reopen the retained image without redrawing.\n3. Use code2image workbench render . to rerun the registered tools; select your current Python, Node, Chromium or external program paths.\n4. Native outputs are under base/outputs or base/exports; they may omit independent text layers.\n\n${base.renderer.kind === "image" ? "The base image has no generator source; only its independent layers can be rerun." : "Sources are the captured declarations for this version; new environments may render differently."}\n`,
    );
    const files: Record<string, string> = {};
    const visit = async (dir: string) => {
      for (const e of await readdir(path.join(temp, dir), {
        withFileTypes: true,
      })) {
        const rel = path.posix.join(dir, e.name);
        if (e.isDirectory()) await visit(rel);
        else if (e.isFile())
          files[rel] = hash(await readFile(path.join(temp, rel)));
        else
          throw new ArtworkError(
            "WB_INTEGRITY",
            "Only regular files are exportable",
          );
      }
    };
    await visit("");
    const {
      projectRoot: _machineRoot,
      sourceBaseId: _sourceBase,
      ...portableBase
    } = base;
    await write(
      "records/workbench-version.json",
      JSON.stringify(
        { schemaVersion: 1, version: v, base: portableBase, baseAssets, files },
        null,
        2,
      ),
    );
    if (empty) await rmdir(destination);
    await rename(temp, destination);
    return {
      versionId,
      destination,
      files: [...Object.keys(files), "records/workbench-version.json"],
    };
  } catch (e) {
    await rm(temp, { recursive: true, force: true });
    throw e;
  }
}
