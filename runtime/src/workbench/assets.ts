import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { PNG } from "pngjs";
import type { Asset } from "./model.js";
import { atomic, directory, hash, json, validId, withLock } from "./io.js";
import { resolveInside } from "../paths.js";
import { ArtworkError } from "../errors.js";
export interface AssetLocation {
  asset: Asset;
  file: string;
}
export async function storeAsset(
  root: string,
  bytes: Buffer,
  mediaType: string,
): Promise<Asset> {
  const sha256 = hash(bytes),
    id = sha256;
  let size: {} = {};
  if (mediaType === "image/png") {
    const p = PNG.sync.read(bytes, { checkCRC: true });
    size = { width: p.width, height: p.height };
  }
  const ext =
    mediaType === "image/png"
      ? "png"
      : mediaType.startsWith("font/")
        ? "font"
        : "bin";
  const file = `.workbench/assets/${id}.${ext}`;
  await directory(root, ".workbench/assets");
  const target = await resolveInside(root, file, false);
  try {
    await writeFile(target, bytes, { flag: "wx", mode: 0o600 });
  } catch (e) {
    if ((e as NodeJS.ErrnoException).code !== "EEXIST") throw e;
    if (hash(await readFile(target)) !== sha256)
      throw new ArtworkError("WB_INTEGRITY", "Asset changed");
  }
  const asset: Asset = { id, mediaType, sha256, ...size };
  await withLock(root, "assets", async () => {
    const index = await json<Record<string, AssetLocation>>(
      root,
      ".workbench/asset-index.json",
      {},
    );
    index[id] = { asset, file };
    await atomic(root, ".workbench/asset-index.json", index);
  });
  return asset;
}
export async function assetFile(
  root: string,
  id: string,
): Promise<AssetLocation> {
  validId(id);
  const index = await json<Record<string, AssetLocation>>(
    root,
    ".workbench/asset-index.json",
    {},
  );
  const item = Object.hasOwn(index, id) ? index[id] : undefined;
  if (!item) throw new ArtworkError("WB_NOT_FOUND", "Unknown asset");
  const file = await resolveInside(root, item.file, true);
  if (hash(await readFile(file)) !== item.asset.sha256)
    throw new ArtworkError("WB_INTEGRITY", "Asset bytes changed");
  return { ...item, file };
}
export async function importPng(
  root: string,
  file: string,
  width: number,
  height: number,
): Promise<Asset> {
  const asset = await storeAsset(root, await readFile(file), "image/png");
  if (asset.width !== width || asset.height !== height)
    throw new ArtworkError(
      "WB_RENDER_FAILED",
      "Preview dimensions differ from artwork canvas",
    );
  return asset;
}
