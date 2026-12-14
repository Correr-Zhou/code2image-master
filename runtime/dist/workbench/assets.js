import { readFile, writeFile } from "node:fs/promises";
import { PNG } from "pngjs";
import { atomic, directory, hash, json, validId, withLock } from "./io.js";
import { resolveInside } from "../paths.js";
import { ArtworkError } from "../errors.js";
export async function storeAsset(root, bytes, mediaType) {
    const sha256 = hash(bytes), id = sha256;
    let size = {};
    if (mediaType === "image/png") {
        const p = PNG.sync.read(bytes, { checkCRC: true });
        size = { width: p.width, height: p.height };
    }
    const ext = mediaType === "image/png"
        ? "png"
        : mediaType.startsWith("font/")
            ? "font"
            : "bin";
    const file = `.workbench/assets/${id}.${ext}`;
    await directory(root, ".workbench/assets");
    const target = await resolveInside(root, file, false);
    try {
        await writeFile(target, bytes, { flag: "wx", mode: 0o600 });
    }
    catch (e) {
        if (e.code !== "EEXIST")
            throw e;
        if (hash(await readFile(target)) !== sha256)
            throw new ArtworkError("WB_INTEGRITY", "Asset changed");
    }
    const asset = { id, mediaType, sha256, ...size };
    await withLock(root, "assets", async () => {
        const index = await json(root, ".workbench/asset-index.json", {});
        index[id] = { asset, file };
        await atomic(root, ".workbench/asset-index.json", index);
    });
    return asset;
}
export async function assetFile(root, id) {
    validId(id);
    const index = await json(root, ".workbench/asset-index.json", {});
    const item = Object.hasOwn(index, id) ? index[id] : undefined;
    if (!item)
        throw new ArtworkError("WB_NOT_FOUND", "Unknown asset");
    const file = await resolveInside(root, item.file, true);
    if (hash(await readFile(file)) !== item.asset.sha256)
        throw new ArtworkError("WB_INTEGRITY", "Asset bytes changed");
    return { ...item, file };
}
export async function importPng(root, file, width, height) {
    const asset = await storeAsset(root, await readFile(file), "image/png");
    if (asset.width !== width || asset.height !== height)
        throw new ArtworkError("WB_RENDER_FAILED", "Preview dimensions differ from artwork canvas");
    return asset;
}
