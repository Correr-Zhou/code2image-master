import { randomUUID } from "node:crypto";
import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import type {
  Scene,
  HostOptions,
  Version,
  WorkbenchManifest,
  EditDoc,
} from "./model.js";
import {
  atomic,
  digest,
  directory,
  hash,
  json,
  subroot,
  validId,
  withLock,
} from "./io.js";
import {
  readState,
  currentBase,
  compositionFiles,
  type StoredVersion,
  type BaseRecord,
} from "./state.js";
import { loadManifest } from "./manifest.js";
import { composeScene } from "./compose.js";
import { resolveInside } from "../paths.js";
import { ArtworkError } from "../errors.js";
export async function storedVersion(
  root: string,
  id: string,
): Promise<StoredVersion> {
  validId(id);
  return json(root, `.workbench/versions/${id}/record.json`);
}
export async function publishVersion(
  root: string,
  kind: Version["kind"],
  base: BaseRecord,
  scene: Scene,
  edits: EditDoc,
  m: WorkbenchManifest,
  revision: string,
  files: Record<string, string>,
  host: HostOptions,
  pending: boolean,
  signal?: AbortSignal,
): Promise<Version> {
  const sceneHash = digest({ scene, files }),
    versions = await json<Version[]>(root, ".workbench/version-index.json", []);
  if (kind === "review") {
    const same = versions.find(
      (v) =>
        v.kind === "review" &&
        v.baseId === base.id &&
        v.sceneHash === sceneHash &&
        v.pendingDrawingChanges === pending,
    );
    if (same) return same;
  }
  const id = randomUUID(),
    dir = await directory(root, `.workbench/versions/${id}`),
    captured: Record<string, string> = {},
    compositorFiles: Record<string, string> = {};
  for (const [file, expected] of Object.entries(files)) {
    if (file.startsWith("compositor:")) {
      const c = m.compositor;
      if (c.kind !== "native") continue;
      const relative = file.slice(11),
        bytes = await readFile(
          await resolveInside(await subroot(root, c.root), relative, true),
        );
      if (hash(bytes) !== expected)
        throw new ArtworkError(
          "WB_CONFLICT",
          "Compositor changed during version capture",
        );
      const target = await resolveInside(dir, "composition/" + relative, false);
      await directory(dir, path.posix.dirname("composition/" + relative));
      await writeFile(target, bytes);
      compositorFiles[relative] = expected;
    } else {
      const bytes = await readFile(await resolveInside(root, file, true)),
        target = await resolveInside(dir, "resources/" + file, false);
      if (hash(bytes) !== expected)
        throw new ArtworkError(
          "WB_CONFLICT",
          "Resources changed during version capture",
        );
      await directory(dir, path.posix.dirname("resources/" + file));
      await writeFile(target, bytes);
      captured[file] = expected;
    }
  }
  // Compose from captured resources; live file edits must not affect this version.
  const frozen = structuredClone(m);
  for (const f of frozen.fonts) {
    f.file = path.posix.relative(
      ".",
      `.workbench/versions/${id}/resources/${f.file}`,
    );
    f.licenseFile = `.workbench/versions/${id}/resources/${f.licenseFile}`;
    f.sourceFile = `.workbench/versions/${id}/resources/${f.sourceFile}`;
  }
  // Resource capture is immutable and verified before composition; asset bytes and registered font hashes are used by the compositor.
  const compositor =
    frozen.compositor.kind === "native"
      ? { ...frozen.compositor, root: `.workbench/versions/${id}/composition` }
      : frozen.compositor;
  const image = await composeScene(
    root,
    { ...scene, fonts: frozen.fonts },
    path.join(dir, "artwork.png"),
    host,
    signal,
    compositor,
  );
  if (signal?.aborted)
    throw new ArtworkError("WORKER_ABORTED", "Composition cancelled");
  const parentId = await json<string | null>(
      root,
      ".workbench/latest.json",
      null,
    ),
    version: Version = {
      id,
      kind,
      parentId,
      baseId: base.id,
      editRevision: revision,
      createdAt: new Date().toISOString(),
      image,
      sceneHash,
      sourceHash: digest({ base: base.sourceHash, files }),
      pendingDrawingChanges: pending,
    };
  await atomic(root, `.workbench/versions/${id}/scene.json`, scene);
  await atomic(root, `.workbench/versions/${id}/record.json`, {
    version,
    scene,
    edits,
    manifest: m,
    files: captured,
    compositorFiles,
  });
  await withLock(root, "publication", async () => {
    const index = await json<Version[]>(
      root,
      ".workbench/version-index.json",
      [],
    );
    index.push(version);
    await atomic(root, ".workbench/version-index.json", index);
    if (kind === "rendered") {
      await atomic(root, ".workbench/base.json", base.id);
      await atomic(root, ".workbench/latest.json", id);
      await atomic(root, ".workbench/head.json", {
        baseId: base.id,
        latestVersionId: id,
      });
    }
  });
  return version;
}
export async function captureReview(
  root: string,
  expectedRevision: string,
  host: HostOptions,
): Promise<Version> {
  return withLock(
    root,
    "render",
    async () => {
      const state = await readState(root);
      if (state.revision !== expectedRevision)
        throw new ArtworkError(
          "WB_CONFLICT",
          "Visible artwork changed before saving note",
        );
      const m = await loadManifest(root),
        base = await currentBase(root);
      if (!base)
        throw new ArtworkError(
          "WB_PREREQUISITE",
          "Update preview before annotating",
        );
      return publishVersion(
        root,
        "review",
        base,
        state.scene,
        state.edits,
        m,
        state.revision,
        await compositionFiles(root, m),
        host,
        state.drawingDirty,
      );
    },
    false,
  );
}
