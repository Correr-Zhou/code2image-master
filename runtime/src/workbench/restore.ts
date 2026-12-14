import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import type { Version, HostOptions, ViewState } from "./model.js";
import type { BaseRecord } from "./state.js";
import { compositionFiles, readState } from "./state.js";
import { loadManifest } from "./manifest.js";
import { atomic, directory, digest, hash, json, subroot } from "./io.js";
import { captureDrawing } from "./capture.js";
import { importPng } from "./assets.js";
import { resolveInside } from "../paths.js";
import { ArtworkError } from "../errors.js";
export async function restoreExport(
  root: string,
  host: HostOptions,
): Promise<ViewState | null> {
  const retained = await json<{
    schemaVersion: number;
    version: Version;
    base: BaseRecord;
    baseAssets: Record<string, string>;
    files: Record<string, string>;
  } | null>(root, "records/workbench-version.json", null);
  if (!retained) return null;
  if (retained.schemaVersion !== 1 || retained.version.kind !== "rendered")
    throw new ArtworkError("WB_INTEGRITY", "Invalid retained version");
  for (const [file, expected] of Object.entries(retained.files))
    if (
      hash(await readFile(await resolveInside(root, file, true))) !== expected
    )
      throw new ArtworkError("WB_INTEGRITY", "Retained file differs: " + file);
  const m = await loadManifest(root),
    c = await captureDrawing(root, m),
    assets: BaseRecord["assets"] = {};
  for (const [id, file] of Object.entries(retained.baseAssets))
    assets[id] = await importPng(
      root,
      await resolveInside(root, file, true),
      id === "base" ? m.canvas.width : retained.base.assets[id].width!,
      id === "base" ? m.canvas.height : retained.base.assets[id].height!,
    );
  const base: BaseRecord = {
    id: c.id,
    sourceHash: digest(c.files),
    drawingHash: c.drawingHash,
    image: assets.base,
    assets,
    files: c.files,
    renderer: m.renderer,
  };
  if (m.renderer.kind === "native")
    for (const file of Object.values(m.renderer.outputs)) {
      const out = await resolveInside(
        root,
        `.workbench/bases/${c.id}/output/${file}`,
        false,
      );
      await directory(
        root,
        path.posix.dirname(`.workbench/bases/${c.id}/output/${file}`),
      );
      await writeFile(
        out,
        await readFile(await resolveInside(root, "base/outputs/" + file, true)),
      );
    }
  await atomic(root, `.workbench/bases/${c.id}/record.json`, base);
  await atomic(root, ".workbench/base.json", c.id);
  const state = await readState(root),
    files = await compositionFiles(root, m),
    id = retained.version.id,
    dir = await directory(root, `.workbench/versions/${id}`),
    captured: Record<string, string> = {},
    compositorFiles: Record<string, string> = {};
  for (const [file, expected] of Object.entries(files)) {
    if (file.startsWith("compositor:")) {
      if (m.compositor.kind !== "native") continue;
      const relative = file.slice(11),
        target = await resolveInside(dir, "composition/" + relative, false);
      await directory(dir, path.posix.dirname("composition/" + relative));
      await writeFile(
        target,
        await readFile(
          await resolveInside(
            await subroot(root, m.compositor.root),
            relative,
            true,
          ),
        ),
      );
      compositorFiles[relative] = expected;
    } else {
      const target = await resolveInside(dir, "resources/" + file, false);
      await directory(dir, path.posix.dirname("resources/" + file));
      await writeFile(
        target,
        await readFile(await resolveInside(root, file, true)),
      );
      captured[file] = expected;
    }
  }
  const image = await importPng(
    root,
    await resolveInside(root, "exports/artwork.png", true),
    m.canvas.width,
    m.canvas.height,
  );
  if (image.sha256 !== retained.version.image.sha256)
    throw new ArtworkError("WB_INTEGRITY", "Retained artwork differs");
  const version: Version = {
    ...retained.version,
    baseId: c.id,
    sceneHash: digest({ scene: state.scene, files }),
    sourceHash: digest({ base: base.sourceHash, files }),
    editRevision: state.revision,
  };
  await writeFile(
    path.join(dir, "artwork.png"),
    await readFile(await resolveInside(root, "exports/artwork.png", true)),
  );
  await atomic(root, `.workbench/versions/${id}/scene.json`, state.scene);
  await atomic(root, `.workbench/versions/${id}/record.json`, {
    version,
    scene: state.scene,
    edits: state.edits,
    manifest: m,
    files: captured,
    compositorFiles,
  });
  await atomic(root, ".workbench/version-index.json", [version]);
  await atomic(root, ".workbench/latest.json", id);
  await atomic(root, ".workbench/head.json", {
    baseId: c.id,
    latestVersionId: id,
  });
  return readState(root);
}
