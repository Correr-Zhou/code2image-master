import type { HistoryEntry, NoteDraft } from "./model.js";
import type { NoteShape } from "../model.js";
import type { WorkbenchApp } from "./main.js";
import type { Box, Layer } from "../model.js";
import { moveNote, resizeNote } from "./note-geometry.js";
import { drawLayerHighlight } from "./layer-highlight.js";
function artworkPoint(app: WorkbenchApp, event: PointerEvent | MouseEvent): { x: number; y: number } {
    const r = app.canvas.getBoundingClientRect();
    return {
        x: Math.max(0, Math.min(app.state.scene.width, (event.clientX - r.left) / app.zoom)),
        y: Math.max(0, Math.min(app.state.scene.height, (event.clientY - r.top) / app.zoom)),
    };
}
function layerAtPoint(app: WorkbenchApp, event: PointerEvent | MouseEvent, pixel: CanvasRenderingContext2D | null): string | null {
    const point = artworkPoint(app, event);
    for (const layer of [...app.edits.layers].reverse()) {
        if (layer.visible === false) continue;
        if (point.x < layer.x || point.y < layer.y || point.x >= layer.x + layer.width || point.y >= layer.y + layer.height) continue;
        if (layer.kind === "image" && pixel) {
            const image = app.sceneNode.querySelector<HTMLImageElement>(`img[data-layer-id="${CSS.escape(layer.id)}"]`);
            if (!image?.complete || !image.naturalWidth || !image.naturalHeight) continue;
            const x = Math.floor((point.x - layer.x) / layer.width * image.naturalWidth);
            const y = Math.floor((point.y - layer.y) / layer.height * image.naturalHeight);
            try {
                // Sample one source pixel; never allocate a full artwork bitmap.
                pixel.clearRect(0, 0, 1, 1);
                pixel.drawImage(image, x, y, 1, 1, 0, 0, 1, 1);
                if (pixel.getImageData(0, 0, 1, 1).data[3] === 0) continue;
            } catch {
                // Use the layer bounds if the browser cannot inspect this image.
            }
        }
        return layer.id;
    }
    return null;
}
export function bindEditor(app: WorkbenchApp): void {
    const sample = document.createElement("canvas");
    sample.width = sample.height = 1;
    const pixel = sample.getContext("2d", { willReadFrequently: true });
    let space = false;
    const keyDown = (e: KeyboardEvent) => {
        if (e.code === "Space" &&
            !(e.target instanceof HTMLInputElement ||
                e.target instanceof HTMLTextAreaElement ||
                e.target instanceof HTMLSelectElement)) {
            space = true;
            e.preventDefault();
        }
    }, keyUp = (e: KeyboardEvent) => {
        if (e.code === "Space")
            space = false;
    };
    document.addEventListener("keydown", keyDown);
    document.addEventListener("keyup", keyUp);
    const previous = app.viewport;
    // Shell rebuilds replace the viewport; retire its global shortcut listeners when detached.
    const observer = new MutationObserver(() => {
        if (!previous.isConnected) {
            document.removeEventListener("keydown", keyDown);
            document.removeEventListener("keyup", keyUp);
            observer.disconnect();
        }
    });
    observer.observe(document.querySelector("#app")!, { childList: true });
    app.viewport.onpointerdown = (event) => {
        const targetElement = event.target instanceof Element ? event.target : null;
        if (event.target instanceof HTMLInputElement ||
            event.target instanceof HTMLTextAreaElement ||
            targetElement?.closest("button, select, a, .note-actions") ||
            app.noteBusy)
            return;
        if (space || event.button === 1) {
      app.fitToViewport = false;
            event.preventDefault();
            const x = event.clientX, y = event.clientY, px = app.panX, py = app.panY;
            gesture(app.viewport, event, (e) => {
                app.panX = px + e.clientX - x;
                app.panY = py + e.clientY - y;
                app.positionCanvas();
            }, () => { });
            return;
        }
        if (app.tab === "compare" || app.compareIds) return;
        if (event.button !== 0) return;
        const noteTarget = targetElement?.closest("[data-note-id]");
        if (noteTarget && app.tab === "notes" && app.tool === "select") {
            const id = noteTarget.getAttribute("data-note-id")!;
            const handle = targetElement?.getAttribute("data-note-resize");
            app.selectNote(id, false);
            const before = structuredClone(app.noteDraft.shape!);
            const startX = event.clientX, startY = event.clientY;
            let changed = false, history: HistoryEntry | undefined;
            app.noteGesture = true;
            gesture(app.viewport, event, e => {
                const sx = e.clientX - startX, sy = e.clientY - startY;
                if (!changed && Math.hypot(sx, sy) < 3) return;
                if (!changed) { app.rememberDraft(id); history = app.undoStack.at(-1); changed = true; }
                const dx = sx / app.zoom / app.state.scene.width, dy = sy / app.zoom / app.state.scene.height;
                app.noteDraft.shape = handle && before.kind === "rect"
                    ? resizeNote(before as Extract<NoteShape, { kind: "rect" }>, handle, dx, dy, Math.min(before.width, 8 / app.zoom / app.state.scene.width), Math.min(before.height, 8 / app.zoom / app.state.scene.height))
                    : moveNote(before, dx, dy);
                drawMarks(app);
            }, cancelled => {
                app.noteGesture = false;
                if (cancelled) {
                    app.noteDraft.shape = before;
                    if (history) app.undoStack = app.undoStack.filter(entry => entry !== history);
                }
                app.noteChanged();
                app.renderPanel();
                if (changed && !cancelled && app.selectedNote) void app.commitNoteShape();
            });
            return;
        }
        if (!app.canvas.contains(event.target as Node | null)) {
            app.selectedNoteId = null;
            app.renderPanel();
            drawMarks(app);
            return;
        }
        if (app.reviewId) {
            app.selectedNoteId = null;
            drawMarks(app);
            return;
        }
        const point = artworkPoint(app, event);
        if (app.tab === "notes" && app.tool === "text") {
            app.addText(point.x, point.y);
            return;
        }
        if (app.tab === "notes" && app.tool === "point") {
            app.beginNote({
                kind: "point",
                x: point.x / app.state.scene.width,
                y: point.y / app.state.scene.height,
            });
            app.finishNote();
            return;
        }
        if (app.tab === "notes" && app.tool === "rect") {
            const start = point, previous = app.selectedNoteId;
            const id = app.beginNote({ kind: "rect", x: point.x / app.state.scene.width, y: point.y / app.state.scene.height, width: 0, height: 0 });
            app.noteGesture = true;
            gesture(app.viewport, event, (e) => {
                const end = artworkPoint(app, e);
                app.noteDraft.shape = {
                    kind: "rect",
                    x: Math.min(start.x, end.x) / app.state.scene.width,
                    y: Math.min(start.y, end.y) / app.state.scene.height,
                    width: Math.abs(end.x - start.x) / app.state.scene.width,
                    height: Math.abs(end.y - start.y) / app.state.scene.height,
                };
                drawMarks(app);
            }, (cancelled) => {
                app.noteGesture = false;
                const shape = app.noteDraft.shape;
                if (cancelled || (shape as Extract<NoteShape, { kind: "rect" }>).width * app.state.scene.width * app.zoom < 6 || (shape as Extract<NoteShape, { kind: "rect" }>).height * app.state.scene.height * app.zoom < 6) {
                    app.noteDrafts.delete(id);
                    app.undoStack = app.undoStack.filter(entry => entry.kind !== "draft" || entry.id !== id);
                    app.selectedNoteId = previous;
                }
                app.finishNote();
            });
            return;
        }
        if (app.tab === "notes") {
            app.selectedNoteId = null;
            app.renderPanel();
            drawMarks(app);
            return;
        }
        const target = event.target instanceof Element
            ? event.target.closest<HTMLElement>("[data-layer-id]")
            : null, resize = event.target instanceof Element &&
            targetElement?.getAttribute("data-resize"), id = resize ? app.selectedId
                : app.tab === "properties" ? layerAtPoint(app, event, pixel) : target?.getAttribute("data-layer-id");
        if (!id) {
            app.select(null);
            return;
        }
        if (app.selectedId !== id || app.selectedNoteId) app.select(id);
        const layer = app.selected;
        if (!layer || (layer.kind === "image" && !layer.editable.length))
            return;
        if (resize && layer.kind === "image" && !layer.editable.some(key => key === "width" || key === "height"))
            return;
        const before = { ...layer }, editable = layer.kind === "text" ? ["x", "y", "width", "height"] : layer.editable;
        const startX = event.clientX, startY = event.clientY;
        const oldPending = app.pendingLayers, oldRedo = [...app.redoStack];
        let changed = false, history: HistoryEntry | undefined;
        app.layerGesture = true;
        if (app.saveTimer) clearTimeout(app.saveTimer);
        gesture(app.viewport, event, (e) => {
            const sx = e.clientX - startX, sy = e.clientY - startY;
            if (!changed && Math.hypot(sx, sy) < 3) return;
            if (!changed) { app.remember(); history = app.undoStack.at(-1); changed = true; }
            const dx = sx / app.zoom, dy = sy / app.zoom;
            const changes: Partial<Pick<Layer, "x" | "y" | "width" | "height">> = {};
            if (layer.kind === "text") {
                const { width: cw, height: ch } = app.state.scene;
                const box = { kind: "rect" as const, x: before.x / cw, y: before.y / ch, width: before.width / cw, height: before.height / ch };
                const next = resize
                    ? resizeNote(box, resize, dx / cw, dy / ch, Math.min(before.width, 8 / app.zoom) / cw, Math.min(before.height, 8 / app.zoom) / ch)
                    : moveNote(box, dx / cw, dy / ch);
                Object.assign(changes, { x: next.x * cw, y: next.y * ch, width: next.width * cw, height: next.height * ch });
            }
            else if (resize) {
                if (editable.includes("width"))
                    changes.width = Math.max(1, Math.min(app.state.scene.width - before.x, before.width + dx));
                if (editable.includes("height"))
                    changes.height = Math.max(1, Math.min(app.state.scene.height - before.y, before.height + dy));
            }
            else {
                if (editable.includes("x"))
                    changes.x = Math.max(0, Math.min(app.state.scene.width - before.width, before.x + dx));
                if (editable.includes("y"))
                    changes.y = Math.max(0, Math.min(app.state.scene.height - before.height, before.y + dy));
            }
            app.edits.layers = app.edits.layers.map(l => l.id === layer.id ? { ...l, ...changes } : l);
            const node = app.sceneNode.querySelector<HTMLElement>(`[data-layer-id="${CSS.escape(layer.id)}"]`);
            if (node) for (const [key, value] of Object.entries(changes)) node.style.setProperty(key === "x" ? "left" : key === "y" ? "top" : key, value + "px");
            app.pendingLayers = true;
            drawMarks(app);
        }, cancelled => {
            app.layerGesture = false;
            if (!changed) {
                if (app.pendingLayers) app.scheduleSave();
                return;
            }
            if (cancelled && changed) {
                app.edits.layers = app.edits.layers.map(l => l.id === before.id ? before : l);
                app.undoStack = app.undoStack.filter(entry => entry !== history);
                app.redoStack = oldRedo;
                app.pendingLayers = oldPending;
                void app.drawCanvas();
            }
            if (app.pendingLayers) app.scheduleSave();
            app.renderPanel();
            drawMarks(app);
        });
    };
    app.viewport.ondblclick = (event) => {
        const targetElement = event.target instanceof Element ? event.target : null;
        if ((app.tab !== "properties" && app.tool !== "select") ||
            app.tab === "notes" ||
            app.reviewId ||
            app.compareIds ||
            !(event.target instanceof Element))
            return;
        if (event.target.closest("[data-resize],button,input,textarea,select,[data-note-id]")) return;
        // Pointer capture sends double-clicks to the viewport. Resolve the selected
        // text box by its actual coordinates when no layer target is available.
        const id = event.target.closest<HTMLElement>("[data-layer-id]")?.dataset.layerId ?? app.selectedId;
        const element = id ? app.sceneNode.querySelector<HTMLElement>(`[data-layer-id="${CSS.escape(id)}"]`) : null;
        const layer = app.edits.layers.find((l) => l.id === id);
        if (!element || layer?.kind !== "text")
            return;
        const point = artworkPoint(app, event);
        const bounds = app.canvas.getBoundingClientRect();
        if (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom || point.x < layer.x || point.x > layer.x + layer.width || point.y < layer.y || point.y > layer.y + layer.height) return;
        event.preventDefault();
        app.remember();
        const input = document.createElement("textarea");
        input.className = "direct-editor";
        input.value = layer.text;
        input.setAttribute("aria-label", app.t("content"));
        element.replaceChildren(input);
        input.focus();
        let composing = false;
        input.addEventListener("compositionstart", () => {
            composing = true;
            app.composing = true;
        });
        input.addEventListener("compositionend", () => {
            composing = false;
            app.composing = false;
        });
        input.onblur = () => {
            app.composing = false;
            app.updateLayer(layer.id, { text: input.value });
            app.renderPanel();
        };
        input.onkeydown = (e) => {
            if (e.key === "Escape" && !composing) {
                input.value = layer.text;
                input.blur();
                e.stopPropagation();
            }
        };
    };
    window.addEventListener("blur", () => {
        space = false;
    }, { once: true });
}
function gesture(element: HTMLElement, event: PointerEvent, move: (event: PointerEvent) => void, finish: (cancelled: boolean) => void): void {
    event.preventDefault();
    element.setPointerCapture(event.pointerId);
    let ended = false;
    const motion = (e: PointerEvent) => {
        if (e.pointerId === event.pointerId)
            move(e);
    };
    const stop = (e: Event & { pointerId?: number }) => {
        if (e?.pointerId !== undefined && e.pointerId !== event.pointerId) return;
        if (ended)
            return;
        ended = true;
        const cancel = e?.type === "pointercancel" ||
            e?.type === "blur" ||
            e?.type === "keydown";
        element.removeEventListener("pointermove", motion);
        element.removeEventListener("pointerup", stop);
        element.removeEventListener("pointercancel", stop);
        element.removeEventListener("lostpointercapture", stop);
        window.removeEventListener("blur", stop);
        document.removeEventListener("keydown", escape);
        if (element.hasPointerCapture(event.pointerId))
            element.releasePointerCapture(event.pointerId);
        finish(cancel);
    };
    const escape = (e: KeyboardEvent) => {
        if (e.key === "Escape")
            stop(e);
    };
    element.addEventListener("pointermove", motion);
    element.addEventListener("pointerup", stop);
    element.addEventListener("pointercancel", stop);
    element.addEventListener("lostpointercapture", stop);
    window.addEventListener("blur", stop);
    document.addEventListener("keydown", escape);
}
export function drawMarks(app: WorkbenchApp): void {
    const ns = "http://www.w3.org/2000/svg", svg = app.marks;
    svg.replaceChildren();
    drawLayerHighlight(app, svg);
    const add = (tag: string, attrs: Record<string, string | number>, text: string | null = null, parent: Element = svg) => {
        const n = document.createElementNS(ns, tag);
        for (const [k, v] of Object.entries(attrs))
            n.setAttribute(k, String(v));
        if (text)
            n.textContent = text;
        parent.append(n);
        return n;
    };
    app.noteActions.hidden = true;
    if (app.tab === "compare" || app.compareIds) return;
    const positionActions = (x: number, y: number, width: number) => {
        const canvas = app.canvas.getBoundingClientRect(), viewport = app.viewport.getBoundingClientRect();
        app.noteActions.hidden = false;
        app.noteActions.style.left = Math.max(8, Math.min(viewport.width - 94, canvas.left - viewport.left + (x + width) * app.zoom - 86)) + "px";
        const anchorY = canvas.top - viewport.top + y * app.zoom;
        app.noteActions.style.top = Math.max(8, Math.min(viewport.height - 54, anchorY - 66 < 8 ? anchorY + 26 : anchorY - 66)) + "px";
        app.noteActions.querySelectorAll<HTMLButtonElement>("button").forEach((button, index) => {
            const key = index === 0 ? (app.selectedNoteId ? "editNote" : "editText") : (app.selectedNoteId ? "deleteNote" : "deleteText");
            button.title = app.t(key);
            button.setAttribute("aria-label", app.t(key));
            button.disabled = app.noteBusy;
        });
    };
    const layer = app.selected;
    if (layer && layer.visible !== false && !app.reviewId && !app.compareIds) {
        const group = add("g", { "data-layer-id": layer.id, class: "layer-selection" });
        add("rect", {
            x: layer.x,
            y: layer.y,
            width: layer.width,
            height: layer.height,
            class: "selection",
        }, null, group);
        if (layer.kind === "text" || layer.editable.some(key => key === "width" || key === "height")) {
            const u = 1 / app.zoom, x = layer.x, y = layer.y, w = layer.width, h = layer.height;
            if (layer.kind === "text") add("rect", { x, y, width: w, height: h, class: "layer-move-hit" }, null, group);
            const handles: readonly (readonly [string, number, number])[] = layer.kind === "text" ? [["nw", x, y], ["n", x+w/2, y], ["ne", x+w, y], ["e", x+w, y+h/2], ["se", x+w, y+h], ["s", x+w/2, y+h], ["sw", x, y+h], ["w", x, y+h/2]] : [["se", x+w, y+h]] as const;
            for (const [handle, hx, hy] of handles) {
                add("rect", { x: hx-8*u, y: hy-8*u, width: 16*u, height: 16*u, "data-resize": handle, class: "layer-grip-hit" }, null, group);
                add("rect", { x: hx-3.5*u, y: hy-3.5*u, width: 7*u, height: 7*u, rx: 1.5*u, "data-resize": handle, class: "handle" }, null, group);
            }
            if (layer.kind === "text") positionActions(x, y, w);
        }
    }
    const notes = app.pendingNotes.filter((n) => app.reviewId
        ? n.viewId === app.reviewId
        : app.state.versions.find((v) => v.id === n.viewId)?.editRevision ===
            app.state.revision);
    const shapes: (NoteDraft & { id: string; shape: NoteShape; number: number })[] = notes.map(n => ({ ...n, ...(app.noteDrafts.get(n.id) ?? {}), number: app.pendingNotes.indexOf(n) + 1 }));
    if (!app.reviewId) {
        for (const [i, draft] of app.unsavedNotes.entries()) {
            if (!draft.revision || draft.revision === app.state.revision) shapes.push({ ...draft, shape: draft.shape!, number: app.pendingNotes.length + i + 1 });
        }
    }
    if (app.compareIds) return;
    for (const item of shapes) {
        const s = item.shape, selected = item.id === app.selectedNoteId;
        const group = add("g", { "data-note-id": item.id, class: "note-mark" + (selected ? " selected" : "") });
        const u = 1 / app.zoom;
        const x = s.x * app.state.scene.width, y = s.y * app.state.scene.height;
        const badge = (bx: number, by: number) => {
            add("circle", { cx: bx, cy: by, r: 17 * u, class: "note-hit" }, null, group);
            add("circle", { cx: bx, cy: by, r: 11 * u, class: "note-point" }, null, group);
            const label = add("text", { x: bx, y: by, "font-size": 11 * u, class: "note-number" }, String(item.number), group);
            label.style.fontSize = 11 * u + "px";
        };
        if (s.kind === "rect") {
            add("rect", {
                x,
                y,
                width: s.width * app.state.scene.width,
                height: s.height * app.state.scene.height,
                rx: 2 * u, class: "note-region",
            }, null, group);
            add("rect", { x, y, width: s.width * app.state.scene.width, height: s.height * app.state.scene.height, class: "note-region-hit" }, null, group);
            badge(x + 12 * u, y - 16 * u);
            if (selected) {
                const w = s.width * app.state.scene.width, h = s.height * app.state.scene.height;
                for (const [handle, hx, hy] of [["nw", x, y], ["n", x+w/2, y], ["ne", x+w, y], ["e", x+w, y+h/2], ["se", x+w, y+h], ["s", x+w/2, y+h], ["sw", x, y+h], ["w", x, y+h/2]] as const) {
                    add("rect", { x: hx-8*u, y: hy-8*u, width: 16*u, height: 16*u, "data-note-resize": handle, class: "note-grip-hit" }, null, group);
                    add("rect", { x: hx-3.5*u, y: hy-3.5*u, width: 7*u, height: 7*u, rx: 1.5*u, "data-note-resize": handle, class: "note-grip" }, null, group);
                }
            }
        } else badge(x, y);
        if (selected) {
            positionActions(x, y, s.kind === "rect" ? s.width * app.state.scene.width : 0);
        }
    }
}
