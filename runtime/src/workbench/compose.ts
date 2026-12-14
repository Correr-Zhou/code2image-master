import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { execFile } from "node:child_process";
import { promisify } from "node:util";
import { chromium } from "playwright-core";
import { PNG } from "pngjs";
import type { Scene, HostOptions, Asset, Compositor } from "./model.js";
import { storeAsset, assetFile } from "./assets.js";
import { directory, hash, subroot } from "./io.js";
import { loadManifest } from "./manifest.js";
import { resolveInside } from "../paths.js";
import { ArtworkError } from "../errors.js";
import { runCommand } from "./native.js";
const exec = promisify(execFile),
  resources = fileURLToPath(new URL("../../../", import.meta.url));
export async function prepareFonts(
  root: string,
  scene: Scene,
  host: HostOptions,
): Promise<void> {
  const texts = scene.layers.filter(l => l.visible !== false).filter(l => l.kind === "text");
  for (const font of scene.fonts) {
    const bytes = await readFile(await resolveInside(root, font.file, true)),
      license = await readFile(
        await resolveInside(root, font.licenseFile, true),
      );
    if (hash(bytes) !== font.sha256 || hash(license) !== font.licenseSha256)
      throw new ArtworkError(
        "WB_INTEGRITY",
        "Font or license differs from its declared hash",
      );
    await storeAsset(root, bytes, "font/ttf");
  }
  if (!texts.length) return;
  const input = await Promise.all(
    texts.map(async (l) => ({
      text: l.text,
      lang: l.lang,
      fonts: await Promise.all(
        l.fontIds.map(
          async (id) =>
            (
              await assetFile(
                root,
                scene.fonts.find((f) => f.id === id)!.sha256,
              )
            ).file,
        ),
      ),
    })),
  );
  // A font may be shared by many layers. Inspect the union once per face/language;
  // intersect each layer's fallback coverage and restrict the result to its text.
  // Font and license hashes above are still checked on every composition.
  const code = `import sys,json
sys.path.insert(0,sys.argv[1])
from font_support import inspect_font
items=json.loads(sys.argv[2])
texts={}
for item in items:
 for font in item['fonts']:
  key=(font,item['lang'])
  texts.setdefault(key,[]).append(item['text'])
missing={key:set(inspect_font(key[0],''.join(parts),key[1])['missingCodepoints']) for key,parts in texts.items()}
print(json.dumps([sorted(set.intersection(*[missing[(font,item['lang'])] for font in item['fonts']]) & {'U+%04X'%ord(c) for c in item['text']}) for item in items]))`;
  try {
    const result = await exec(
      host.python ?? process.env.CODE2IMAGE_PYTHON ?? "python3",
      [
        "-B",
        "-c",
        code,
        path.join(resources, "scripts"),
        JSON.stringify(input),
      ],
      { timeout: host.timeoutMs ?? 60000, maxBuffer: 1000000 },
    );
    const missing = JSON.parse(result.stdout) as string[][];
    if (missing.some((v) => v.length))
      throw new ArtworkError(
        "WB_FONT_MISSING",
        "Declared fonts do not cover the artwork text: " +
          missing.flat().slice(0, 12).join(", "),
      );
  } catch (e) {
    if (e instanceof ArtworkError) throw e;
    throw new ArtworkError(
      "WB_PREREQUISITE",
      "Font inspection needs a Python environment with fonttools",
    );
  }
}
export async function composeScene(
  root: string,
  scene: Scene,
  destination: string,
  host: HostOptions,
  signal?: AbortSignal,
  override?: Compositor,
): Promise<Asset> {
  if (signal?.aborted)
    throw new ArtworkError("WORKER_ABORTED", "Composition cancelled");
  scene = { ...scene, layers: scene.layers.filter(layer => layer.visible !== false) };
  await prepareFonts(root, scene, host);
  const manifest = await loadManifest(root),
    compositor = override ?? manifest.compositor;
  if (!scene.layers.length) {
    const image = new PNG({ width: scene.width, height: scene.height });
    image.data.fill(0);
    const bytes = PNG.sync.write(image);
    await writeFile(destination, bytes);
    return storeAsset(root, bytes, "image/png");
  }
  if (scene.layers.length === 1 && scene.layers[0].id === "base") {
    const file = await assetFile(root, scene.assets.base.id);
    await writeFile(destination, await readFile(file.file));
    return file.asset;
  }
  if (compositor.kind === "native") {
    const c = compositor,
      sourceRoot = await subroot(root, c.root),
      out = path.dirname(destination),
      request = path.join(out, "scene-request.json"),
      assetFiles: Record<string, string> = {};
    for (const a of Object.values(scene.assets))
      assetFiles[a.id] = (await assetFile(root, a.id)).file;
    for (const f of scene.fonts)
      assetFiles[f.sha256] = (await assetFile(root, f.sha256)).file;
    await writeFile(request, JSON.stringify({ scene, assetFiles }));
    await runCommand(
      c.program,
      c.args.map((a) =>
        a === "{scene}" ? request : a === "{outputDir}" ? out : a,
      ),
      sourceRoot,
      path.join(out, "composition.log"),
      host,
      signal,
    );
    const bytes = await readFile(path.join(out, "artwork.png"));
    await writeFile(destination, bytes);
    return (await import("./assets.js")).importPng(
      root,
      path.join(out, "artwork.png"),
      scene.width,
      scene.height,
    );
  }
  const browserPath = host.browser ?? process.env.CODE2IMAGE_BROWSER;
  if (!browserPath)
    throw new ArtworkError(
      "WB_PREREQUISITE",
      "Set CODE2IMAGE_BROWSER or pass --browser for text composition",
    );
  let browser;
  try {
    browser = await chromium.launch({
      executablePath: browserPath,
      headless: true,
      args: ["--no-sandbox"],
    });
  } catch {
    throw new ArtworkError(
      "WB_PREREQUISITE",
      "Selected Chromium executable is unavailable",
    );
  }
  const abort = () => {
    void browser.close();
  };
  signal?.addEventListener("abort", abort, { once: true });
  try {
    const page = await browser.newPage({
      viewport: { width: scene.width, height: scene.height },
      deviceScaleFactor: 1,
    });
    const assets = new Map<string, { bytes: Buffer; type: string }>();
    const usedIds = new Set(scene.layers.flatMap(l => l.kind === "text" ? l.fontIds : []));
    const usedFonts = scene.fonts.filter(f => usedIds.has(f.id));
    for (const a of Object.values(scene.assets)) {
      const file = await assetFile(root, a.id);
      assets.set(a.id, { bytes: await readFile(file.file), type: a.mediaType });
    }
    for (const f of usedFonts) {
      const file = await assetFile(root, f.sha256);
      assets.set(f.sha256, {
        bytes: await readFile(file.file),
        type: "font/ttf",
      });
    }
    const source = await readFile(
      new URL("../../dist/workbench/client/scene.js", import.meta.url),
      "utf8",
    );
    const payload = JSON.stringify({ ...scene, fonts: usedFonts }).replace(/</g, "\\u003c");
    await page.route("**/*", async (route) => {
      const url = new URL(route.request().url());
      if (url.origin !== "http://workbench.local") return route.abort();
      if (url.pathname === "/scene.js")
        return route.fulfill({ contentType: "text/javascript", body: source });
      const item = assets.get(url.pathname.slice("/assets/".length));
      if (url.pathname.startsWith("/assets/") && item)
        return route.fulfill({ contentType: item.type, body: item.bytes });
      if (url.pathname === "/")
        return route.fulfill({
          contentType: "text/html; charset=utf-8",
          body: `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;background:transparent}</style></head><body><div id="artwork"></div><script type="module">import{mountScene}from'/scene.js';try{const scene=${payload},urls={},families={};for(const a of Object.values(scene.assets))urls[a.id]='/assets/'+a.id;await Promise.all(scene.fonts.map(async f=>{families[f.id]='wb-'+f.id;const face=new FontFace(families[f.id],'url(/assets/'+f.sha256+')');document.fonts.add(await face.load());}));mountScene(document.querySelector('#artwork'),scene,urls,families);await Promise.all([...document.images].map(i=>i.decode()));await document.fonts.ready;for(const l of scene.layers)if(l.kind==='text'){const el=[...document.querySelectorAll('[data-layer-id]')].find(e=>e.dataset.layerId===l.id);if(el.scrollHeight>el.clientHeight+1)throw Error('Text overflows its box: '+l.name);}window.wbReady=true;}catch(e){window.wbError=e.message;}</script></body></html>`,
        });
      return route.abort();
    });
    await page.goto("http://workbench.local/");
    await page.waitForFunction(
      () =>
        Boolean(
          (window as unknown as { wbReady?: boolean; wbError?: string })
            .wbReady || (window as unknown as { wbError?: string }).wbError,
        ),
      {},
      { timeout: host.timeoutMs ?? 60000 },
    );
    const error = await page.evaluate(
      () => (window as unknown as { wbError?: string }).wbError,
    );
    if (error) throw new ArtworkError("WB_COMPOSITION_FAILED", error);
    const bytes = await page
      .locator("#artwork")
      .screenshot({ omitBackground: true });
    await writeFile(destination, bytes);
    return storeAsset(root, bytes, "image/png");
  } finally {
    signal?.removeEventListener("abort", abort);
    await browser.close();
  }
}
