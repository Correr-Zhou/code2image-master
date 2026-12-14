import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import type { FontResource } from "./model.js";
import { loadManifest, object } from "./manifest.js";
import { readState } from "./state.js";
import { atomic, directory, hash, json, validId, withLock } from "./io.js";
import { storeAsset } from "./assets.js";
import { resolveInside } from "../paths.js";
import { ArtworkError } from "../errors.js";

const library = fileURLToPath(new URL("../../workbench-fonts/", import.meta.url));
interface FontChoice { id: string; family: string; sha256: string; licenseSha256: string }
async function catalog(): Promise<FontChoice[]> {
  try {
    const data = JSON.parse(await readFile(path.join(library, "catalog.json"), "utf8"));
    return data.fonts;
  } catch (error) {
    if ((error as NodeJS.ErrnoException).code === "ENOENT") return [];
    throw error;
  }
}
export async function fontChoices(root: string) {
  const manifest = await loadManifest(root), available = await catalog();
  const preferred = await json<string[]>(root, ".workbench/artwork-fonts.json", []);
  return {
    registered: manifest.fonts.map(font => ({ id: font.id, family: font.family })),
    available: available.filter(font => !manifest.fonts.some(existing => existing.id === font.id))
      .map(font => ({ id: font.id, family: font.family, artwork: Array.isArray(preferred) && preferred.includes(font.id) })),
  };
}

/** Register a bundled face only when selected. Copy its license and source with it
 * so interactive viewing, headless rendering and source export use the same bytes. */
export async function registerFont(root: string, request: { id: string; expectedRevision: string }) {
  return withLock(root, "edit", async () => {
    object(request, ["id", "expectedRevision"]);
    validId(request.id);
    const before = await readState(root);
    if (before.revision !== request.expectedRevision)
      throw new ArtworkError("WB_CONFLICT", "Artwork changed before selecting the font");
    const manifest = await loadManifest(root);
    if (manifest.fonts.some(font => font.id === request.id)) return before;
    const choice = (await catalog()).find(font => font.id === request.id);
    if (!choice) throw new ArtworkError("WB_NOT_FOUND", "Font is not in the workbench library");
    const fontBytes = await readFile(path.join(library, choice.id, "font.ttf"));
    const license = await readFile(path.join(library, choice.id, "LICENSE"));
    if (hash(fontBytes) !== choice.sha256 || hash(license) !== choice.licenseSha256)
      throw new ArtworkError("WB_INTEGRITY", "Workbench font or license changed");
    const base = "assets/workbench-fonts/library-" + choice.id;
    await directory(root, base);
    const font: FontResource = {
      id: choice.id, family: choice.family, file: base + "/font.ttf",
      licenseFile: base + "/LICENSE", sourceFile: base + "/source.json",
      sha256: choice.sha256, licenseSha256: choice.licenseSha256,
    };
    await writeFile(await resolveInside(root, font.file, false), fontBytes);
    await writeFile(await resolveInside(root, font.licenseFile, false), license);
    await writeFile(await resolveInside(root, font.sourceFile, false), await readFile(path.join(library, choice.id, "source.json")));
    await storeAsset(root, fontBytes, "font/ttf");
    manifest.fonts.push(font);
    await atomic(root, "workbench.json", manifest);
    return readState(root);
  });
}
