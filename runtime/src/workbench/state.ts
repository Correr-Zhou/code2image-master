import { readFile } from "node:fs/promises";
import type {
  WorkbenchManifest,
  ViewState,
  PatchCommand,
  EditDoc,
  Scene,
  Scalar,
} from "./model.js";
import {
  loadManifest,
  validateEdits,
  pointerTarget,
  bindingValue,
  object,
  text,
  invalid,
} from "./manifest.js";
import {
  digest,
  json,
  atomic,
  withLock,
  subroot,
  hash,
  validId,
} from "./io.js";
import { resolveInside } from "../paths.js";
import { loadProject } from "../project.js";
import { declaredProjectFiles } from "../snapshot.js";
import { ArtworkError } from "../errors.js";
export interface BaseRecord {
  id: string;
  sourceHash: string;
  drawingHash: string;
  image: Scene["assets"][string];
  assets: Scene["assets"];
  files: Record<string, string>;
  runId?: string;
  projectRoot?: string;
  sourceBaseId?: string;
  renderer: WorkbenchManifest["renderer"];
}
export interface StoredVersion {
  version: ViewState["versions"][number];
  scene: Scene;
  edits: EditDoc;
  manifest: WorkbenchManifest;
  files: Record<string, string>;
  compositorFiles: Record<string, string>;
}
export async function drawingFiles(
  root: string,
  m: WorkbenchManifest,
): Promise<{ sourceRoot: string; files: string[] }> {
  const r = m.renderer;
  if (r.kind === "image") return { sourceRoot: root, files: [r.path] };
  const sourceRoot = await subroot(root, r.root);
  const files =
    r.kind === "project"
      ? declaredProjectFiles(await loadProject(sourceRoot))
      : [
          ...r.sources,
          r.paramsFile,
          ...m.bindings.map((b) => b.file),
          ...(r.environment ? [r.environment.file] : []),
        ];
  return { sourceRoot, files: [...new Set(files)].sort() };
}
export async function drawingDigest(
  root: string,
  m: WorkbenchManifest,
): Promise<string> {
  const d = await drawingFiles(root, m);
  const files: Record<string, string> = {};
  for (const p of d.files)
    files[p] = hash(await readFile(await resolveInside(d.sourceRoot, p, true)));
  return digest({ renderer: m.renderer, files });
}
export async function compositionFiles(
  root: string,
  m: WorkbenchManifest,
): Promise<Record<string, string>> {
  const files: Record<string, string> = {};
  for (const f of m.fonts)
    for (const p of [f.file, f.licenseFile, f.sourceFile])
      files[p] = hash(await readFile(await resolveInside(root, p, true)));
  for (const a of Object.values(m.assets))
    if (a.kind === "file")
      files[a.path] = hash(
        await readFile(await resolveInside(root, a.path, true)),
      );
  if (m.compositor.kind === "native") {
    const cr = await subroot(root, m.compositor.root);
    for (const p of m.compositor.sources)
      files["compositor:" + p] = hash(
        await readFile(await resolveInside(cr, p, true)),
      );
  }
  return files;
}
export async function currentBase(
  root: string,
  supplied?: string | null,
): Promise<BaseRecord | null> {
  const head = await json<{ baseId: string } | null>(
    root,
    ".workbench/head.json",
    null,
  );
  const id =
    supplied === undefined
      ? (head?.baseId ??
        (await json<string | null>(root, ".workbench/base.json", null)))
      : supplied;
  return id
    ? json<BaseRecord>(root, `.workbench/bases/${validId(id)}/record.json`)
    : null;
}
export async function readState(root: string): Promise<ViewState> {
  const m = await loadManifest(root),
    edits = await json<EditDoc>(root, m.editsFile);
  validateEdits(edits, m);
  const drawingHash = await drawingDigest(root, m),
    files = await compositionFiles(root, m),
    revision = digest({ m, edits, drawingHash, files });
  const values: Record<string, Scalar> = {};
  const sourceRoot =
    m.renderer.kind === "image" ? root : await subroot(root, m.renderer.root);
  for (const b of m.bindings) {
    const data = await json<unknown>(sourceRoot, b.file),
      target = pointerTarget(data, b.pointer);
    bindingValue(b, target.parent[target.key]);
    values[b.id] = target.parent[target.key] as Scalar;
  }
  const head = await json<{
      baseId: string | null;
      latestVersionId: string | null;
    } | null>(root, ".workbench/head.json", null),
    base = await currentBase(root, head?.baseId),
    latestVersionId = head
      ? head.latestVersionId
      : await json<string | null>(root, ".workbench/latest.json", null);
  const versions = await json<ViewState["versions"]>(
      root,
      ".workbench/version-index.json",
      [],
    ),
    notes = await json<ViewState["notes"]>(root, ".workbench/notes.json", []);
  const scene: Scene = {
    ...m.canvas,
    layers: edits.layers,
    assets: base?.assets ?? {},
    fonts: m.fonts,
  };
  const latest = latestVersionId
    ? versions.find((v) => v.id === latestVersionId)
    : undefined;
  return {
    artworkId: m.id,
    title: (await json<{ title: string } | null>(root, ".workbench/title.json", null))?.title ?? m.title,
    revision: digest({ revision, baseId: base?.id ?? null, latestVersionId }),
    edits,
    values,
    scene,
    baseId: base?.id ?? null,
    latestVersionId,
    drawingDirty: !base || base.drawingHash !== drawingHash,
    compositionDirty: !latest || latest.sceneHash !== digest({ scene, files }),
    bindings: m.bindings,
    versions,
    notes,
  };
}
export async function renameArtwork(root: string, request: { expectedTitle: string; title: string }): Promise<{ title: string }> {
  return withLock(root, "edit", async () => {
    object(request, ["expectedTitle", "title"]);
    text(request.title, 200);
    const title = request.title.trim();
    if (!title) invalid("Artwork name is empty");
    if ((await readState(root)).title !== request.expectedTitle)
      throw new ArtworkError("WB_CONFLICT", "Artwork name changed elsewhere; reload before renaming");
    // A label change should not invalidate artwork anchors or require rendering.
    await atomic(root, ".workbench/title.json", { title });
    return { title };
  });
}
export async function patchState(
  root: string,
  command: PatchCommand,
): Promise<ViewState> {
  return withLock(root, "edit", async () => {
    object(
      command,
      command.kind === "parameter"
        ? ["expectedRevision", "kind", "id", "value"]
        : ["expectedRevision", "kind", "edits"],
    );
    const current = await readState(root);
    if (current.revision !== command.expectedRevision)
      throw new ArtworkError(
        "WB_CONFLICT",
        "Artwork changed; reload before saving",
      );
    const m = await loadManifest(root);
    if (command.kind === "parameter") {
      const binding = m.bindings.find((b) => b.id === command.id);
      if (!binding) invalid("Unknown binding");
      bindingValue(binding, command.value);
      const sr = await subroot(root, (m.renderer as { root: string }).root),
        data = await json<unknown>(sr, binding.file),
        target = pointerTarget(data, binding.pointer);
      target.parent[target.key] = command.value;
      await atomic(sr, binding.file, data);
    } else if (command.kind === "layers") {
      validateEdits(command.edits, m);
      const images = current.edits.layers.filter((l) => l.kind === "image"),
        next = command.edits.layers.filter((l) => l.kind === "image");
      if (images.length !== next.length)
        invalid("Cannot add or remove image layers");
      const nextById = new Map(next.map(layer => [layer.id, layer]));
      for (const a of images) {
        const b = nextById.get(a.id);
        if (!b) invalid("Cannot add or remove image layers");
        for (const key of Object.keys(a) as (keyof typeof a)[]) {
          if (
            key !== "visible" &&
            !a.editable.includes(key as never) &&
            digest(a[key]) !== digest(b[key])
          )
            invalid("Cannot change undeclared layer property");
        }
      }
      await atomic(root, m.editsFile, command.edits);
    } else invalid("Unknown patch");
    return readState(root);
  });
}
