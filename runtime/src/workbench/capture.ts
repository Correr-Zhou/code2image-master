import { randomUUID } from "node:crypto";
import { readFile, writeFile, symlink, stat } from "node:fs/promises";
import path from "node:path";
import type { WorkbenchManifest, HostOptions, ViewState } from "./model.js";
import { loadManifest } from "./manifest.js";
import { atomic, directory, digest, hash, subroot, withLock } from "./io.js";
import { resolveInside } from "../paths.js";
import {
  currentBase,
  drawingFiles,
  drawingDigest,
  readState,
  type BaseRecord,
} from "./state.js";
import { storeAsset, importPng } from "./assets.js";
import { programHost, runCommand } from "./native.js";
import { ArtworkError } from "../errors.js";
import { readLatest } from "../records.js";
import { renderProject } from "../runner.js";
import { prepareProject } from "../environments/prepare.js";
import { BackendRegistry } from "../adapters/registry.js";
import { createNodeAdapter } from "../adapters/node.js";
import { createPythonAdapter } from "../adapters/python.js";
import { createBrowserAdapter } from "../adapters/browser.js";
import { createExternalAdapter } from "../adapters/external.js";
export interface DrawingCapture {
  id: string;
  sourceRoot: string;
  originalRoot: string;
  files: Record<string, string>;
  drawingHash: string;
}
export async function captureDrawing(
  root: string,
  m: WorkbenchManifest,
): Promise<DrawingCapture> {
  const id = randomUUID(),
    sourceRoot = await directory(root, `.workbench/bases/${id}/source`),
    declared = await drawingFiles(root, m),
    before = await drawingDigest(root, m),
    files: Record<string, string> = {};
  for (const file of declared.files) {
    const bytes = await readFile(
        await resolveInside(declared.sourceRoot, file, true),
      ),
      target = await resolveInside(sourceRoot, file, false);
    await directory(
      sourceRoot,
      path.posix.dirname(file) === "." ? "capture" : path.posix.dirname(file),
    );
    await writeFile(target, bytes, { flag: "wx" });
    files[file] = hash(bytes);
  }
  if (before !== (await drawingDigest(root, m)))
    throw new ArtworkError("WB_CONFLICT", "Source changed during capture");
  return {
    id,
    sourceRoot,
    originalRoot: declared.sourceRoot,
    files,
    drawingHash: digest({ renderer: m.renderer, files }),
  };
}
function registry(host: HostOptions): BackendRegistry {
  const r = new BackendRegistry();
  r.register(createNodeAdapter());
  r.register(createPythonAdapter());
  r.register(createBrowserAdapter());
  for (const [id, file] of Object.entries(host.adapters ?? {}))
    r.register(createExternalAdapter(id, file));
  return r;
}
export async function completeBase(
  root: string,
  m: WorkbenchManifest,
  c: DrawingCapture,
  host: HostOptions,
  signal?: AbortSignal,
): Promise<BaseRecord> {
  const renderer = m.renderer,
    out = await directory(root, `.workbench/bases/${c.id}/output`);
  let imageFile: string,
    runId: string | undefined,
    projectRoot: string | undefined;
  if (renderer.kind === "image")
    imageFile = await resolveInside(c.sourceRoot, renderer.path, true);
  else if (renderer.kind === "native") {
    const prepared = await programHost(c.originalRoot, renderer, host, signal);
    const dependencyRoot = prepared.dependencyRoot ?? c.originalRoot;
    if (await stat(path.join(dependencyRoot, "node_modules")).catch(() => null))
      await symlink(
        path.join(dependencyRoot, "node_modules"),
        path.join(c.sourceRoot, "node_modules"),
        "dir",
      );
    const args = renderer.args.map((arg) =>
      arg === "{params}"
        ? path.join(c.sourceRoot, renderer.paramsFile)
        : arg === "{outputDir}"
          ? out
          : /^\{output:[A-Za-z0-9_-]+\}$/.test(arg)
            ? path.join(
                out,
                renderer.outputs[arg.slice(8, -1)] ??
                  (() => {
                    throw new ArtworkError(
                      "WB_INVALID",
                      "Unknown output placeholder",
                    );
                  })(),
              )
            : arg,
    );
    for (const file of Object.values(renderer.outputs))
      await directory(
        out,
        path.posix.dirname(file) === "." ? "output" : path.posix.dirname(file),
      );
    await runCommand(
      renderer.program,
      args,
      c.sourceRoot,
      path.join(out, "execution.log"),
      prepared.host,
      signal,
    );
    for (const file of Object.values(renderer.outputs))
      await resolveInside(out, file, true);
    imageFile = await resolveInside(
      out,
      renderer.outputs[renderer.preview],
      true,
    );
  } else {
    const prepared = await prepareProject(c.originalRoot, {
      host,
      cacheRoot: host.cacheRoot,
      allowLarge: host.allowLarge,
      signal,
    });
    if (prepared.status !== "ready")
      throw new ArtworkError(
        "WB_PREREQUISITE",
        "Project environment is not ready",
      );
    // The runner uses the workbench's already frozen project. Prepared dependencies remain outside it.
    if (await stat(path.join(c.originalRoot, "node_modules")).catch(() => null))
      await symlink(
        path.join(c.originalRoot, "node_modules"),
        path.join(c.sourceRoot, "node_modules"),
        "dir",
      );
    const result = await renderProject(c.sourceRoot, registry(host), {
      host,
      environmentBindings: prepared.bindings,
      cache: true,
      signal,
      onSnapshot: async () => {},
    });
    if (result.record.status !== "success")
      throw new ArtworkError(
        result.record.error?.code ?? "WB_RENDER_FAILED",
        result.record.error?.message ?? "Project rendering failed",
      );
    runId = result.record.runId;
    projectRoot = c.sourceRoot;
    imageFile = await resolveInside(
      result.runDir,
      result.record.exports[renderer.target],
      true,
    );
  }
  for (const [file, expected] of Object.entries(c.files))
    if (
      hash(await readFile(await resolveInside(c.sourceRoot, file, true))) !==
      expected
    )
      throw new ArtworkError(
        "WB_INTEGRITY",
        "Drawing modified captured source",
      );
  if (signal?.aborted)
    throw new ArtworkError("WORKER_ABORTED", "Drawing cancelled");
  const image = await importPng(
      root,
      imageFile,
      m.canvas.width,
      m.canvas.height,
    ),
    assets: BaseRecord["assets"] = { base: image };
  for (const [id, a] of Object.entries(m.assets)) {
    let file: string;
    if (a.kind === "file") file = await resolveInside(root, a.path, true);
    else if (a.kind === "native-output") {
      if (renderer.kind !== "native")
        throw new ArtworkError("WB_INVALID", "Native asset requires native renderer");
      file = await resolveInside(out, renderer.outputs[a.output], true);
    }
    else {
      if (!projectRoot || !runId)
        throw new ArtworkError("WB_INVALID", "Missing project asset");
      const run = await readLatest(projectRoot),
        node = run?.record.nodes.find((n) => n.id === a.node),
        artifact = node?.artifacts[a.output];
      if (!run || !artifact)
        throw new ArtworkError("WB_INVALID", "Unknown project output");
      file = await resolveInside(run.runDir, artifact.path, true);
    }
    assets[id] = await storeAsset(root, await readFile(file), "image/png");
  }
  const record: BaseRecord = {
    id: c.id,
    sourceHash: digest(c.files),
    drawingHash: c.drawingHash,
    image,
    assets,
    files: c.files,
    renderer,
    ...(runId ? { runId, projectRoot } : {}),
  };
  await atomic(root, `.workbench/bases/${c.id}/record.json`, record);
  return record;
}
export async function initializeBase(
  root: string,
  host: HostOptions,
): Promise<ViewState> {
  return withLock(root, "edit", async () => {
    if (await currentBase(root)) return readState(root);
    const restored = await (
      await import("./restore.js")
    ).restoreExport(root, host);
    if (restored) return restored;
    const m = await loadManifest(root);
    // Native descriptors have no attested previous run; opening stays cheap. The first Update runs their registered command.
    if (m.renderer.kind === "native") {
      if (!m.renderer.initialImage) return readState(root);
      const c = await captureDrawing(root, m),
        image = await importPng(
          root,
          await resolveInside(c.originalRoot, m.renderer.initialImage, true),
          m.canvas.width,
          m.canvas.height,
        );
      const base: BaseRecord = {
        id: c.id,
        sourceHash: digest(c.files),
        drawingHash: "",
        image,
        assets: { base: image },
        files: c.files,
        renderer: m.renderer,
      };
      for (const [id, a] of Object.entries(m.assets)) {
        const initial = a.kind === "file" ? a.path
          : a.kind === "native-output" ? a.initialImage : undefined;
        if (initial)
          base.assets[id] = await storeAsset(
            root, await readFile(await resolveInside(root, initial, true)), "image/png",
          );
      }
      await atomic(root, `.workbench/bases/${c.id}/record.json`, base);
      await atomic(root, ".workbench/base.json", c.id);
      return readState(root);
    }
    const c = await captureDrawing(root, m);
    let base: BaseRecord;
    if (m.renderer.kind === "image")
      base = await completeBase(root, m, c, host);
    else {
      const run = await readLatest(c.originalRoot);
      if (!run)
        throw new ArtworkError(
          "WB_PREREQUISITE",
          "Render the project once before opening its workbench",
        );
      const image = await importPng(
        root,
        await resolveInside(
          run.runDir,
          run.record.exports[m.renderer.target],
          true,
        ),
        m.canvas.width,
        m.canvas.height,
      );
      // Capture the successful run's sources, rather than assigning today's source to yesterday's image.
      const sourceRoot = path.join(run.runDir, "snapshot");
      for (const [file] of Object.entries(c.files)) {
        const bytes = await readFile(
          await resolveInside(sourceRoot, file, true),
        );
        await writeFile(await resolveInside(c.sourceRoot, file, true), bytes);
        c.files[file] = hash(bytes);
      }
      base = {
        id: c.id,
        sourceHash: digest(c.files),
        drawingHash: digest({ renderer: m.renderer, files: c.files }),
        image,
        assets: { base: image },
        files: c.files,
        renderer: m.renderer,
        runId: run.record.runId,
        projectRoot: c.originalRoot,
      };
      await atomic(root, `.workbench/bases/${c.id}/record.json`, base);
    }
    base = await refreshAssetBase(root, m, base);
    await atomic(root, ".workbench/base.json", base.id);
    await atomic(root, ".workbench/head.json", {
      baseId: base.id,
      latestVersionId: null,
    });
    return readState(root);
  });
}

/** Refresh declared independent assets without rerunning the generator or mutating an old base. */
export async function refreshAssetBase(
  root: string,
  m: WorkbenchManifest,
  base: BaseRecord,
): Promise<BaseRecord> {
  const assets: BaseRecord["assets"] = { base: base.image };
  for (const [id, a] of Object.entries(m.assets)) {
    let file: string;
    if (a.kind === "file") file = await resolveInside(root, a.path, true);
    else if (a.kind === "native-output") {
      if (base.renderer.kind !== "native")
        throw new ArtworkError("WB_INVALID", "Native asset requires native renderer");
      file = await resolveInside(
        root,
        `.workbench/bases/${base.sourceBaseId ?? base.id}/output/${base.renderer.outputs[a.output]}`,
        true,
      );
    }
    else {
      if (!base.projectRoot || !base.runId)
        throw new ArtworkError("WB_INVALID", "No captured project output");
      const run = await (
        await import("../records.js")
      ).readRun(base.projectRoot, base.runId);
      const artifact = run.record.nodes.find((n) => n.id === a.node)?.artifacts[
        a.output
      ];
      if (!artifact)
        throw new ArtworkError(
          "WB_INVALID",
          "Unknown independent project output",
        );
      file = await resolveInside(run.runDir, artifact.path, true);
    }
    assets[id] = await storeAsset(root, await readFile(file), "image/png");
  }
  if (digest(assets) === digest(base.assets)) return base;
  const id = randomUUID(),
    next: BaseRecord = {
      ...base,
      id,
      assets,
      sourceBaseId: base.sourceBaseId ?? base.id,
    };
  await atomic(root, `.workbench/bases/${id}/record.json`, next);
  return next;
}
