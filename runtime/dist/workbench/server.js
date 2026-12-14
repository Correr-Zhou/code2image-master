import { createServer } from "node:http";
import { randomBytes, randomUUID, timingSafeEqual } from "node:crypto";
import { readFile, rm } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { initializeBase } from "./capture.js";
import { readState, patchState, renameArtwork } from "./state.js";
import { loadManifest, object, invalid } from "./manifest.js";
import { atomic, digest, directory, validId, json } from "./io.js";
import { assetFile, storeAsset } from "./assets.js";
import { updatePreview } from "./render.js";
import { saveNote, updateNote, deleteNote, reverseNoteChange } from "./feedback.js";
import { exportVersion } from "./export.js";
import { zipDirectory } from "./archive.js";
import { body, errorStatus, respond, isLoopbackOrigin } from "./http.js";
import { ArtworkError } from "../errors.js";
import { fontChoices, registerFont } from "./fonts.js";
import { saveJob, recoverJob, publicJob } from "./jobs.js";
export async function startServer(root, options = {}) {
    root = path.resolve(root);
    const host = options.host ?? {}, locale = options.locale ?? "en";
    await initializeBase(root, host);
    const manifest = await loadManifest(root), token = randomBytes(32).toString("hex"), jobs = new Map(), downloads = new Map();
    let closing;
    for (const f of manifest.fonts) {
        const asset = await storeAsset(root, await readFile(path.join(root, f.file)), "font/ttf");
        if (asset.sha256 !== f.sha256)
            throw new ArtworkError("WB_INTEGRITY", "Declared font changed");
    }
    const clientSource = fileURLToPath(new URL("../../src/workbench/client/", import.meta.url));
    const clientBuild = fileURLToPath(new URL("../../dist/workbench/client/", import.meta.url));
    const server = createServer(async (req, res) => {
        try {
            const hostHeader = req.headers.host ?? "";
            if (!/^(?:localhost|127\.0\.0\.1|\[::1\])(?::\d+)?$/.test(hostHeader)) {
                respond(res, 403, { code: "WB_FORBIDDEN" });
                return;
            }
            const url = new URL(req.url ?? "/", `http://${hostHeader}`), p = url.pathname;
            res.setHeader("X-Content-Type-Options", "nosniff");
            res.setHeader("Referrer-Policy", "no-referrer");
            if (!p.startsWith("/api/")) {
                if (req.method !== "GET") {
                    respond(res, 405, {});
                    return;
                }
                const name = p === "/" ? "index.html" : p.slice(1);
                if (!/^[a-z0-9-]+\.(?:js|css|html|ttf|woff2)$/.test(name)) {
                    respond(res, 404, {});
                    return;
                }
                try {
                    const compiled = name.endsWith(".js") && name !== "startup.js";
                    const bytes = await readFile(path.join(compiled ? clientBuild : clientSource, name));
                    res.writeHead(200, {
                        "Content-Type": name.endsWith(".js")
                            ? "text/javascript"
                            : name.endsWith(".css")
                                ? "text/css"
                                : name.endsWith(".ttf")
                                    ? "font/ttf"
                                    : name.endsWith(".woff2")
                                        ? "font/woff2"
                                        : "text/html; charset=utf-8",
                        "Cache-Control": "no-cache",
                        "Content-Security-Policy": "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' blob: data:; font-src 'self' blob:; connect-src 'self'; object-src 'none'; base-uri 'none'",
                    });
                    res.end(bytes);
                }
                catch {
                    respond(res, 404, { code: "WB_NOT_FOUND" });
                }
                return;
            }
            const supplied = req.headers.authorization ?? "", expected = "Bearer " + token;
            if (supplied.length !== expected.length ||
                !timingSafeEqual(Buffer.from(supplied), Buffer.from(expected))) {
                respond(res, 401, { code: "WB_UNAUTHORIZED" });
                return;
            }
            if (!["GET", "HEAD"].includes(req.method ?? "GET") &&
                req.headers.origin !== undefined &&
                !isLoopbackOrigin(req.headers.origin)) {
                respond(res, 403, { code: "WB_FORBIDDEN" });
                return;
            }
            if (p === "/api/status" && req.method === "GET") {
                respond(res, 200, {
                    artworkId: manifest.id,
                    pid: process.pid,
                    locale,
                    root,
                });
                return;
            }
            if (p === "/api/state" && req.method === "GET") {
                const state = await readState(root), etag = '"' + digest(state) + '"';
                if (req.headers["if-none-match"] === etag) {
                    res.writeHead(304, { ETag: etag });
                    res.end();
                }
                else
                    respond(res, 200, state, { ETag: etag });
                return;
            }
            if (p === "/api/state" && req.method === "PATCH") {
                respond(res, 200, await patchState(root, (await body(req))));
                return;
            }
            if (p === "/api/title" && req.method === "PATCH") {
                respond(res, 200, await renameArtwork(root, (await body(req))));
                return;
            }
            if (p === "/api/fonts" && req.method === "GET") {
                respond(res, 200, await fontChoices(root));
                return;
            }
            if (p === "/api/fonts" && req.method === "POST") {
                respond(res, 200, await registerFont(root, (await body(req))));
                return;
            }
            if (p.startsWith("/api/assets/") && req.method === "GET") {
                const file = await assetFile(root, p.slice("/api/assets/".length));
                res.writeHead(200, {
                    "Content-Type": file.asset.mediaType,
                    "Cache-Control": "private, max-age=3600",
                });
                res.end(await readFile(file.file));
                return;
            }
            if (p === "/api/render" && req.method === "POST") {
                const request = object(await body(req), ["expectedRevision"]);
                const state = await readState(root);
                if (request.expectedRevision !== state.revision)
                    throw new ArtworkError("WB_CONFLICT", "Artwork changed before render");
                if ([...jobs.values()].some((j) => j.status === "running" || j.status === "queued"))
                    throw new ArtworkError("WB_BUSY", "Preview is already updating");
                const id = randomUUID(), controller = new AbortController(), job = {
                    id,
                    status: "queued",
                    expectedRevision: state.revision,
                    startedAt: new Date().toISOString(),
                    ownerPid: process.pid,
                    ...(!state.drawingDirty && !state.compositionDirty && state.latestVersionId ? { versionId: state.latestVersionId } : {}),
                    controller,
                    done: Promise.resolve(),
                };
                await saveJob(root, job);
                jobs.set(id, job);
                job.done = (async () => {
                    job.status = "running";
                    try {
                        await saveJob(root, job);
                        const v = await updatePreview(root, host, controller.signal, request.expectedRevision);
                        job.versionId = v.id;
                        job.status = "succeeded";
                    }
                    catch (e) {
                        const interrupted = controller.signal.aborted && !!closing;
                        job.status = controller.signal.aborted && !interrupted ? "cancelled" : "failed";
                        job.error = interrupted ? {
                            code: "WB_JOB_INTERRUPTED",
                            message: "The preview service stopped during this update. Your edits are saved; click Update again.",
                        } : {
                            code: e instanceof ArtworkError ? e.code : "WB_RENDER_FAILED",
                            message: e.message,
                        };
                    }
                    finally {
                        try {
                            await saveJob(root, job);
                        }
                        catch (e) {
                            console.error("Workbench job record could not be saved:", job.id, e.message);
                        }
                    }
                })();
                respond(res, 202, { jobId: id });
                return;
            }
            const match = /^\/api\/jobs\/([A-Za-z0-9_-]+)(\/cancel)?$/.exec(p);
            if (match) {
                const job = jobs.get(match[1]);
                if (!job) {
                    const recovered = await recoverJob(root, match[1]);
                    if (!recovered)
                        throw new ArtworkError("WB_NOT_FOUND", "Unknown job");
                    if (!match[2] && req.method === "GET") {
                        respond(res, 200, publicJob(recovered));
                        return;
                    }
                    throw new ArtworkError("WB_JOB_INTERRUPTED", "This update belongs to a previous preview session; check its status or update again.");
                }
                if (match[2] && req.method === "POST") {
                    job.controller.abort();
                    respond(res, 202, { jobId: job.id });
                    return;
                }
                if (!match[2] && req.method === "GET") {
                    respond(res, 200, publicJob(job));
                    return;
                }
            }
            if (p === "/api/notes" && req.method === "POST") {
                const note = await saveNote(root, (await body(req)), host);
                respond(res, 201, { ...note, changeId: `create-${note.id}` });
                return;
            }
            const noteMatch = /^\/api\/notes\/([A-Za-z0-9_-]+)$/.exec(p);
            if (noteMatch && (req.method === "PATCH" || req.method === "DELETE")) {
                const request = await body(req);
                respond(res, 200, req.method === "PATCH"
                    ? await updateNote(root, noteMatch[1], request)
                    : await deleteNote(root, noteMatch[1], request));
                return;
            }
            const changeMatch = /^\/api\/note-changes\/([A-Za-z0-9_-]+)\/undo$/.exec(p);
            if (changeMatch && req.method === "POST") {
                respond(res, 200, await reverseNoteChange(root, changeMatch[1]));
                return;
            }
            if (p === "/api/export" && req.method === "POST") {
                const request = object(await body(req), ["versionId", "format"]);
                if (typeof request.versionId !== "string" ||
                    !["png", "source"].includes(request.format))
                    invalid("Invalid export");
                const id = randomUUID(), dir = await directory(root, `.workbench/downloads/${id}`);
                const isSource = request.format === "source", name = `${isSource ? "source" : "artwork"}-${manifest.id}.${isSource ? "zip" : "png"}`, file = path.join(dir, name);
                await exportVersion(root, request.versionId, isSource ? path.join(dir, "source") : file, request.format);
                if (isSource)
                    await zipDirectory(path.join(dir, "source"), file);
                downloads.set(id, {
                    file,
                    name,
                    type: isSource ? "application/zip" : "image/png",
                });
                respond(res, 201, { downloadId: id, name: downloads.get(id).name });
                return;
            }
            if (p.startsWith("/api/downloads/") && req.method === "GET") {
                const item = downloads.get(validId(p.slice("/api/downloads/".length)));
                if (!item)
                    throw new ArtworkError("WB_NOT_FOUND", "Unknown download");
                res.writeHead(200, {
                    "Content-Type": item.type,
                    "Content-Disposition": `attachment; filename="${item.name}"`,
                });
                res.end(await readFile(item.file));
                return;
            }
            if (p === "/api/shutdown" && req.method === "POST") {
                respond(res, 200, { status: "stopping" });
                setImmediate(() => {
                    void handle.close();
                });
                return;
            }
            respond(res, 404, { code: "WB_NOT_FOUND" });
        }
        catch (e) {
            respond(res, errorStatus(e), {
                code: e instanceof ArtworkError ? e.code : "WB_FAILED",
                message: e.message,
            });
        }
    });
    await new Promise((resolve, reject) => {
        server.once("error", reject);
        server.listen(options.port ?? 0, "127.0.0.1", () => {
            server.removeListener("error", reject);
            resolve();
        });
    });
    const address = server.address();
    if (!address || typeof address === "string")
        throw new Error("Missing local server address");
    const handle = {
        origin: `http://127.0.0.1:${address.port}`,
        token,
        artworkId: manifest.id,
        close() {
            closing ??= (async () => {
                for (const job of jobs.values())
                    job.controller.abort();
                await Promise.all([...jobs.values()].map((j) => j.done));
                await new Promise((resolve) => server.close(() => resolve()));
                const session = await json(root, ".workbench/session.json", null);
                if (session?.token === token)
                    await rm(path.join(root, ".workbench/session.json"), { force: true });
                options.onClose?.();
            })();
            return closing;
        },
    };
    try {
        await atomic(root, ".workbench/session.json", {
            origin: handle.origin,
            token,
            artworkId: manifest.id,
            pid: process.pid,
            locale,
            root,
        });
    }
    catch (e) {
        await handle.close().catch(() => { });
        throw e;
    }
    return handle;
}
