import { mkdir, readFile, writeFile, copyFile, realpath, } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { PNG } from "pngjs";
import { readState, patchState } from "./state.js";
import { updatePreview } from "./render.js";
import { initializeBase } from "./capture.js";
import { startServer } from "./server.js";
import { activeSession, openSession, stopSession } from "./lifecycle.js";
import { listNotes, markHandled } from "./feedback.js";
import { exportVersion } from "./export.js";
import { loadProject } from "../project.js";
import { relativePath, resolveInside } from "../paths.js";
import { ArtworkError } from "../errors.js";
const resourceRoot = fileURLToPath(new URL("../../../", import.meta.url));
export async function initWorkbench(root, selection) {
    const fontCatalog = JSON.parse(await readFile(path.join(resourceRoot, "fonts/manifest.json"), "utf8"));
    const fonts = [];
    if (!!selection.image === !!selection.target)
        throw new ArtworkError("WB_INVALID", "Choose exactly one existing image or project target");
    let canvas;
    if (selection.image) {
        const png = PNG.sync.read(await readFile(await resolveInside(root, selection.image, true)));
        canvas = { width: png.width, height: png.height };
    }
    else {
        const project = await loadProject(root);
        if (!Object.hasOwn(project.manifest.exports, selection.target))
            throw new ArtworkError("WB_INVALID", "Unknown project export");
        canvas = {
            width: project.manifest.canvas.width,
            height: project.manifest.canvas.height,
        };
    }
    try {
        await readFile(path.join(root, "workbench.json"));
        throw new ArtworkError("DESTINATION_EXISTS", "Workbench is already registered");
    }
    catch (e) {
        if (e.code !== "ENOENT")
            throw e;
    }
    for (const f of fontCatalog.fonts.filter((f) => f.defaultInstall)) {
        const dir = "assets/workbench-fonts/" + f.id;
        await mkdir(path.join(root, dir), { recursive: true });
        const fontFile = await realpath(path.join(resourceRoot, f.font.bundledPath)).catch(() => path.join(resourceRoot, "fonts/defaults", f.id, f.font.filename));
        const licenseFile = await realpath(path.join(resourceRoot, f.license.bundledPath)).catch(() => path.join(resourceRoot, "fonts/defaults", f.id, f.license.filename));
        await copyFile(fontFile, path.join(root, dir, "font.ttf"));
        await copyFile(licenseFile, path.join(root, dir, "LICENSE"));
        await writeFile(path.join(root, dir, "source.json"), JSON.stringify(f));
        fonts.push({
            id: f.id,
            family: f.family,
            file: dir + "/font.ttf",
            licenseFile: dir + "/LICENSE",
            sourceFile: dir + "/source.json",
            sha256: f.font.sha256,
            licenseSha256: f.license.sha256,
        });
    }
    const m = {
        schemaVersion: 1,
        id: "artwork-" + Date.now(),
        title: path.basename(root),
        canvas,
        renderer: selection.image
            ? { kind: "image", path: relativePath(selection.image) }
            : { kind: "project", root: ".", target: selection.target },
        compositor: { kind: "browser" },
        editsFile: "workbench.edits.json",
        bindings: [],
        fonts,
        assets: {},
    };
    await writeFile(path.join(root, "workbench.edits.json"), JSON.stringify({
        schemaVersion: 1,
        layers: [
            {
                kind: "image",
                id: "base",
                name: "Artwork",
                asset: "base",
                ...canvas,
                x: 0,
                y: 0,
                editable: [],
            },
        ],
    }), { flag: "wx" });
    await writeFile(path.join(root, "workbench.json"), JSON.stringify(m, null, 2), { flag: "wx" });
}
export async function workbenchMain(argv) {
    const [command, rawRoot, ...args] = argv;
    if (!rawRoot || !command) {
        console.log("Usage: code2image workbench init|inspect|open|serve|status|stop|patch|render|feedback|handled|export <artwork> [options]");
        return 1;
    }
    const options = new Map(), programs = {}, adapters = {};
    let outputJson = false;
    for (let i = 0; i < args.length; i++) {
        const flag = args[i];
        if (flag === "--json") {
            outputJson = true;
            continue;
        }
        if (flag === "--pending") {
            options.set(flag, "true");
            continue;
        }
        if (!flag.startsWith("--") || !args[i + 1])
            throw new ArtworkError("WB_INVALID", "Unknown or missing option");
        const value = args[++i];
        if (flag === "--program" || flag === "--adapter") {
            const at = value.indexOf("=");
            if (at < 1)
                throw new ArtworkError("WB_INVALID", "Use name=path");
            (flag === "--program" ? programs : adapters)[value.slice(0, at)] =
                path.resolve(value.slice(at + 1));
        }
        else {
            if (![
                "--lang",
                "--port",
                "--node",
                "--python",
                "--browser",
                "--timeout-ms",
                "--cache-root",
                "--target",
                "--image",
                "--file",
                "--ids",
                "--version",
                "--format",
                "--to",
            ].includes(flag))
                throw new ArtworkError("WB_INVALID", "Unknown option " + flag);
            options.set(flag, value);
        }
    }
    const root = await realpath(path.resolve(rawRoot)), locale = (options.get("--lang") ?? "en");
    if (!["zh", "en"].includes(locale))
        throw new ArtworkError("WB_INVALID", "Language must be zh or en");
    const host = {
        node: options.get("--node"),
        python: options.get("--python"),
        browser: options.get("--browser"),
        cacheRoot: options.get("--cache-root"),
        timeoutMs: options.has("--timeout-ms")
            ? Number(options.get("--timeout-ms"))
            : undefined,
        programs,
        adapters,
    };
    const port = options.has("--port")
        ? Number(options.get("--port"))
        : undefined;
    if (port !== undefined &&
        (!Number.isInteger(port) || port < 0 || port > 65535))
        throw new ArtworkError("WB_INVALID", "Invalid port");
    if (host.timeoutMs !== undefined &&
        (!Number.isFinite(host.timeoutMs) || host.timeoutMs <= 0))
        throw new ArtworkError("WB_INVALID", "Invalid timeout");
    const print = (value) => console.log(JSON.stringify(value, null, outputJson ? undefined : 2));
    if (command === "init") {
        await initWorkbench(root, {
            image: options.get("--image"),
            target: options.get("--target"),
        });
        await initializeBase(root, host);
        print({ status: "ready", root });
    }
    else if (command === "inspect")
        print(await readState(root));
    else if (command === "patch") {
        const file = options.get("--file");
        if (!file)
            throw new ArtworkError("WB_INVALID", "Provide --file");
        print(await patchState(root, JSON.parse(await readFile(path.resolve(file), "utf8"))));
    }
    else if (command === "render")
        print(await updatePreview(root, host));
    else if (command === "feedback") {
        const notes = await listNotes(root, options.has("--pending"));
        print({
            root,
            notes: notes.map((n) => ({
                ...n,
                image: path.join(root, ".workbench/versions", n.viewId, "artwork.png"),
            })),
        });
    }
    else if (command === "handled") {
        const ids = options.get("--ids"), v = options.get("--version");
        if (!ids || !v)
            throw new ArtworkError("WB_INVALID", "Provide IDs and rendered version");
        await markHandled(root, ids.split(","), v);
        print({ status: "recorded" });
    }
    else if (command === "export") {
        const version = options.get("--version"), to = options.get("--to"), format = options.get("--format");
        if (!version || !to || !["png", "source"].includes(format ?? ""))
            throw new ArtworkError("WB_INVALID", "Provide version, format and destination");
        print(await exportVersion(root, version, to, format));
    }
    else if (command === "status") {
        const session = await activeSession(root);
        print(session
            ? {
                status: "running",
                origin: session.origin,
                pid: session.pid,
                artworkId: session.artworkId,
            }
            : { status: "stopped" });
    }
    else if (command === "stop")
        print({ status: (await stopSession(root)) ? "stopping" : "stopped" });
    else if (command === "open") {
        const forwarded = args.filter((a) => a !== "--json");
        const s = await openSession(root, forwarded);
        const url = s.origin + "/?lang=" + locale + "#token=" + s.token;
        print({ url, root, stop: `code2image workbench stop ${root}` });
    }
    else if (command === "serve") {
        let finish;
        const closed = new Promise((resolve) => {
            finish = resolve;
        });
        const server = await startServer(root, {
            port,
            locale,
            host,
            onClose: finish,
        });
        const session = {
            origin: server.origin,
            token: server.token,
            artworkId: server.artworkId,
            pid: process.pid,
            locale,
            root,
        };
        if (process.send)
            process.send({ kind: "ready", session });
        else
            print({
                url: server.origin + "/?lang=" + locale + "#token=" + server.token,
            });
        const stop = () => {
            void server.close();
        };
        process.on("SIGINT", stop);
        process.on("SIGTERM", stop);
        try {
            await closed;
        }
        finally {
            process.removeListener("SIGINT", stop);
            process.removeListener("SIGTERM", stop);
        }
    }
    else
        throw new ArtworkError("WB_INVALID", "Unknown workbench command");
    return 0;
}
