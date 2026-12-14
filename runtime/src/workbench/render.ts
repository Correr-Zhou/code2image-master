import type { HostOptions, Version } from "./model.js";
import { ArtworkError } from "../errors.js";
import { withLock, lock, json, atomic } from "./io.js";
import { readState, currentBase, compositionFiles } from "./state.js";
import { loadManifest } from "./manifest.js";
import { captureDrawing, completeBase, refreshAssetBase } from "./capture.js";
import { publishVersion } from "./versions.js";
export async function updatePreview(
  root: string,
  host: HostOptions,
  signal?: AbortSignal,
  expectedRevision?: string,
): Promise<Version> {
  return withLock(
    root,
    "render",
    async () => {
      const release = await lock(root, "edit");
      let state: Awaited<ReturnType<typeof readState>>;
      let m, files, capture, base;
      try {
        state = await readState(root);
        if (
          expectedRevision !== undefined &&
          state.revision !== expectedRevision
        )
          throw new ArtworkError(
            "WB_CONFLICT",
            "Artwork changed before snapshot",
          );
        if (signal?.aborted)
          throw new ArtworkError("WORKER_ABORTED", "Drawing cancelled");
        if (!state.drawingDirty && !state.compositionDirty) {
          const latest = state.versions.find(v => v.id === state.latestVersionId);
          if (latest) return latest;
        }
        m = await loadManifest(root);
        files = await compositionFiles(root, m);
        base = await currentBase(root);
        if (!(await json(root, ".workbench/head.json", null)))
          await atomic(root, ".workbench/head.json", {
            baseId: base?.id ?? null,
            latestVersionId: state.latestVersionId,
          });
        if (!base || state.drawingDirty)
          capture = await captureDrawing(root, m);
      } finally {
        await release();
      }
      if (capture) base = await completeBase(root, m!, capture, host, signal);
      base = await refreshAssetBase(root, m!, base!);
      const scene = { ...state!.scene, assets: base!.assets };
      return publishVersion(
        root,
        "rendered",
        base!,
        scene,
        state!.edits,
        m!,
        state!.revision,
        files!,
        host,
        false,
        signal,
      );
    },
    false,
  );
}
