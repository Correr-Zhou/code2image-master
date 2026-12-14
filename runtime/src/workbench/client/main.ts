import type { Note } from "../model.js";
import type { LabelKey } from "./i18n.js";
import type {
  ViewState,
  EditDoc,
  Layer,
  Locale,
  Theme,
  Scalar,
  NoteShape,
  Version,
} from "../model.js";
import type { Tool, Tab, SaveStatus, Draft, HistoryEntry, NoteDraft, FontChoices, NoteChange, ArtworkHistory } from "./model.js";
import { WorkbenchAPI, ApiError } from "./api.js";
import { translate } from "./i18n.js";
import { icon } from "./icons.js";
import { element, button, option } from "./dom.js";
import { mountScene } from "./scene.js";
import { renderPanel } from "./panels.js";
import { bindEditor, drawMarks } from "./editor.js";
import { exportDialog, renderComparison } from "./review.js";
import { bindSegment, updateSegment, reveal, reducedMotion } from "./motion.js";
import { formatHandoff } from "./handoff.js";
import { readUpdateJob } from "./update-job.js";

const WORKBENCH_BRAND = "Code2Image Master";

export class WorkbenchApp {
    api = new WorkbenchAPI();
    state!: ViewState;
    edits!: EditDoc;
    values: Record<string, Scalar> = {};
    locale!: Locale;
    theme!: Theme;
    selectedId: string | null = null;
    tool: Tool = "select";
    tab: Tab = "notes";
    saveStatus: SaveStatus = "saved";
    updateStartedAt: number | null = null;
    themeTimer?: ReturnType<typeof setTimeout>;
    fitToViewport = true;
    viewportObserver!: ResizeObserver;
    zoom = 1;
    panX = 0;
    panY = 0;
    noteDrafts = new Map<string, NoteDraft>([["scratch", { body: "" }]]);
    selectedNoteId: string | null = null;
    noteBusy = false;
    noteGesture = false;
    layerGesture = false;
    segmentCleanup: (() => void)[] = [];
    fontChoices: FontChoices = { registered: [], available: [] };
    reviewId: string | null = null;
    compareIds: [string, string] | null = null;
    conflict = false;
    online = true;
    composing = false;
    jobId: string | null = null;
    panel!: HTMLElement;
    toolDock!: HTMLElement;
    hintNode!: HTMLElement;
    hintIndex = 0;
    hintKeys: LabelKey[] = ["tipNotes", "tipPan", "tipText", "tipUpdate", "tipHandoff", "tipCompare"];
    canvas!: HTMLElement;
    sceneNode!: HTMLElement;
    marks!: SVGSVGElement;
    noteActions!: HTMLElement;
    viewport!: HTMLElement;
    stage!: HTMLElement;
    saveNode!: HTMLElement;
    statusNode!: HTMLElement;
    updateButton!: HTMLButtonElement;
    cancelButton!: HTMLButtonElement;
    zoomInput!: HTMLInputElement;
    exportButton!: HTMLButtonElement;
    urls: Record<string, string> = {};
    families: Record<string, string> = {};
    fonts = new Set();
    undoStack: HistoryEntry[] = [];
    redoStack: HistoryEntry[] = [];
    pendingLayers = false;
    pendingParameters = new Map();
    saveTimer?: ReturnType<typeof setTimeout>;
    saves: Promise<void> = Promise.resolve();
    etag = "";
    drawId = 0;
    polling = false;
    constructor() {
        this.locale =
            (sessionStorage.getItem("c2i-locale") ??
                new URLSearchParams(location.search).get("lang")) === "zh"
                ? "zh"
                : "en";
        this.theme =
            sessionStorage.getItem("c2i-theme") === "dark" ? "dark" : "light";
    }
    t(key: LabelKey): string {
        return translate(this.locale, key);
    }
    async start(): Promise<void> {
        const [result, fontChoices] = await Promise.all([
            this.api.state<ViewState>(),
            this.api.request<FontChoices>("fonts"),
        ]);
        this.state = result.value!;
        this.etag = result.etag;
        this.edits = structuredClone(this.state.edits);
        this.values = { ...this.state.values };
        this.fontChoices = fontChoices;
        this.restoreDraft();
        this.renderShell();
        const interfaceReady = async () => {
            await Promise.all([
                '400 14px "UI Manrope"',
                '500 14px "UI Manrope"',
                '400 14px "UI CJK"',
            ].map(face => document.fonts.load(face).catch(() => [])));
            document.documentElement.removeAttribute("data-loading");
            document.querySelector("#app")!.removeAttribute("aria-busy");
        };
        await Promise.all([interfaceReady(), this.drawCanvas()]);
        this.fit();
        document.documentElement.dataset.ready = "true";
        setInterval(() => {
            void this.poll();
        }, 2000);
        setInterval(() => {
            if (!document.hidden && this.hintNode?.isConnected && !this.hintNode.matches(":hover")) {
                this.hintIndex = (this.hintIndex + 1) % this.hintKeys.length;
                this.updateTip();
            }
        }, 8000);
        window.addEventListener("beforeunload", (event) => {
            if (this.pendingLayers ||
                this.pendingParameters.size ||
                this.saveStatus === "saving" ||
                this.noteDirty) {
                event.preventDefault();
                event.returnValue = "";
            }
        });
        document.addEventListener("keydown", (event) => this.keydown(event));
        if (this.pendingLayers && !this.conflict)
            this.scheduleSave();
    }
    snapshot(): HistoryEntry {
        return {
            edits: structuredClone(this.edits),
            parameters: { ...this.values },
        };
    }
    remember(): void {
        this.undoStack.push(this.snapshot());
        if (this.undoStack.length > 80)
            this.undoStack.shift();
        this.redoStack = [];
    }
    get pending(): boolean {
        return this.pendingLayers || this.pendingParameters.size > 0;
    }
    get dirty(): boolean {
        return (this.pending || this.state.drawingDirty || this.state.compositionDirty);
    }
    get selected(): Layer | undefined {
        return this.edits.layers.find((l) => l.id === this.selectedId);
    }
    get noteDraft(): NoteDraft {
        const id = this.selectedNoteId ?? "scratch";
        if (!this.noteDrafts.has(id)) {
            const note = this.state?.notes.find(n => n.id === id);
            this.noteDrafts.set(id, note ? { body: note.body, shape: structuredClone(note.shape), expectedNote: structuredClone(note) } : { body: "" });
        }
        return this.noteDrafts.get(id)!;
    }
    set noteDraft(value: NoteDraft) { this.noteDrafts.set(this.selectedNoteId ?? "scratch", value); }
    get selectedNote() { return this.state.notes.find(n => n.id === this.selectedNoteId); }
    get pendingNotes() { return this.state.notes.filter(n => !n.handled); }
    get unsavedNotes() {
        return [...this.noteDrafts].filter(([id, draft]) => id.startsWith("draft-") && draft.shape).map(([id, draft]) => ({ id, ...draft, shape: draft.shape! }));
    }
    get noteDirty() {
        return [...this.noteDrafts].some(([id, draft]) => {
            const saved = this.state?.notes.find(n => n.id === id);
            if (saved?.handled) return false;
            return saved ? saved.body !== draft.body || ["kind", "x", "y", "width", "height"].some(k => (saved.shape as unknown as Record<string, unknown>)[k] !== (draft.shape as unknown as Record<string, unknown> | undefined)?.[k]) : !!(draft.body || draft.shape);
        });
    }
    rememberDraft(id: string) {
        this.undoStack.push({ kind: "draft", id, draft: structuredClone(this.noteDrafts.get(id) ?? null) });
        this.redoStack = [];
    }
    beginNote(shape: NoteShape) {
        const id = "draft-" + crypto.randomUUID();
        this.rememberDraft(id);
        this.noteDrafts.set(id, { body: this.selectedNoteId ? "" : this.noteDraft.body, shape, revision: this.state.revision });
        this.selectedNoteId = id;
        this.selectedId = null;
        this.reviewId = null;
        this.tab = "notes";
        return id;
    }
    finishNote() {
        if (this.selectedNoteId?.startsWith("draft-") && this.noteDraft.body && this.noteDrafts.get("scratch")?.body === this.noteDraft.body)
            this.noteDrafts.set("scratch", { body: "" });
        this.noteChanged();
        this.renderPanel();
    }
    selectNote(id: string, redraw = true) {
        if (this.state.notes.find(n => n.id === id)?.handled) return;
        const previousView = this.reviewId;
        this.selectedNoteId = id;
        this.selectedId = null;
        this.tool = "select";
        this.tab = "notes";
        this.compareIds = null;
        const note = this.selectedNote;
        this.reviewId = note && this.state.versions.find(v => v.id === note.viewId)?.editRevision !== this.state.revision ? note.viewId : null;
        void this.noteDraft;
        this.renderPanel();
        if (redraw || previousView !== this.reviewId) void this.drawCanvas();
        else drawMarks(this);
    }
    renderShell(): void {
        document.title = this.state.title + " · " + WORKBENCH_BRAND;
        document.documentElement.lang = this.locale;
        document.documentElement.dataset.theme = this.theme;
        const app = element("div", "app"), top = element("header", "topbar");
        const brand = element("div", "brand"), mark = element("span", "brandmark");
        brand.title = WORKBENCH_BRAND;
        mark.append(icon("brand"));
        brand.append(mark, element("span", "", WORKBENCH_BRAND));
        const title = element("div", "artwork-title");
        const name = element("strong", "", this.state.title);
        name.title = this.state.title;
        const rename = button("", () => this.renameArtwork(title, name, rename), "icon-only plain rename-button");
        rename.title = this.t("rename");
        rename.setAttribute("aria-label", this.t("rename"));
        rename.append(icon("rename"));
        title.append(name, rename);
        const actions = element("div", "global-actions");
        const undo = button(this.t("undo"), () => this.undo());
        undo.prepend(icon("undo"));
    undo.title = this.t("undo");
        const redo = button(this.t("redo"), () => this.redo());
        redo.prepend(icon("redo"));
    redo.title = this.t("redo");
        this.saveNode = element("span", "save-status");
        this.saveNode.setAttribute("role", "status");
        this.saveNode.setAttribute("aria-label", this.t("saveStatus"));
        const theme = button("", () => {
            clearTimeout(this.themeTimer);
            document.documentElement.classList.add("theme-transition");
            this.theme = this.theme === "light" ? "dark" : "light";
            sessionStorage.setItem("c2i-theme", this.theme);
            document.documentElement.dataset.theme = this.theme;
            const label = this.t(this.theme === "light" ? "dark" : "light");
            theme.setAttribute("aria-label", label);
            theme.title = label;
            this.themeTimer = setTimeout(() => document.documentElement.classList.remove("theme-transition"), 400);
        }, "icon-only theme-toggle");
        const themeLabel = this.t(this.theme === "light" ? "dark" : "light");
        theme.textContent = "";
        theme.setAttribute("aria-label", themeLabel);
        theme.title = themeLabel;
        for (const name of ["moon", "sun"] as const) {
            const symbol = icon(name);
            symbol.classList.add("theme-" + name);
            theme.append(symbol);
        }
        const language = element("select", "language-select");
        language.setAttribute("aria-label", this.t("language"));
        language.append(option("zh", "中文"), option("en", "English"));
        language.value = this.locale;
        language.onchange = () => {
            this.locale = language.value as Locale;
            document.querySelector(".toast")?.remove();
            sessionStorage.setItem("c2i-locale", this.locale);
            this.renderShell();
            void this.drawCanvas();
        };
        this.exportButton = button(this.t("export"), () => exportDialog(this), "");
        this.exportButton.prepend(icon("export"));
        actions.append(theme, language, this.exportButton);
        top.append(brand, title, actions);
        const workspace = element("main", "workspace"), sidebar = element("aside", "sidebar");
        this.toolDock = element("div", "tool-dock");
        const tools = element("div", "tools");
        tools.setAttribute("role", "group");
        tools.setAttribute("aria-label", this.t("noteTools"));
        for (const [tool, key, shape, caption] of [
            ["select", "select", "select", "select"],
            ["text", "newText", "textAdd", "text"],
            ["point", "point", "point", "toolPoint"],
            ["rect", "rect", "rect", "toolRegion"],
        ] as const) {
            const b = button("", () => this.setTool(tool), this.tool === tool ? "active" : "");
            b.dataset.tool = tool;
            b.title = this.t(key);
            b.setAttribute("aria-label", this.t(key));
            b.append(icon(shape), element("span", "tool-label", this.t(caption)));
            b.setAttribute("aria-pressed", String(this.tool === tool));
            tools.append(b);
        }
        const tabs = element("div", "tabs");
        tabs.setAttribute("role", "tablist");
        tabs.setAttribute("aria-label", this.t("workbench"));
        for (const key of [
            "notes",
            "properties",
            "parameters",
            "compare",
        ] as const) {
            const b = button(this.t(key), () => {
                const switchComparison = this.tab === "compare" || key === "compare";
                this.tab = key;
                if (key !== "compare")
                    this.compareIds = null;
                this.renderPanel();
                void this.drawCanvas().then(() => { if (switchComparison) this.fit(); });
            }, this.tab === key ? "active" : "");
            b.setAttribute("role", "tab");
            b.setAttribute("aria-selected", String(this.tab === key));
            b.dataset.tab = key;
            tabs.append(b);
        }
        this.panel = element("section", "panel");
        this.panel.setAttribute("aria-label", this.t(this.tab));
        this.toolDock.append(tools);
        sidebar.append(tabs, this.panel);
        const area = element("section", "canvas-area"), bar = element("div", "preview-bar");
        const previewActions = element("div", "preview-actions");
        previewActions.setAttribute("role", "group");
        previewActions.setAttribute("aria-label", this.t("preview"));
        this.updateButton = button(this.t("update"), () => this.runUpdate(), "primary");
        this.cancelButton = button(this.t("cancel"), async () => {
            if (this.jobId)
                await this.api.request("jobs/" + this.jobId + "/cancel", "POST");
        });
        previewActions.append(undo, redo, this.updateButton, this.cancelButton);
        bar.append(previewActions);
        const zoom = element("div", "zoom-controls"), fit = button(this.t("fit"), () => this.fit());
        fit.prepend(icon("fit"));
    fit.title = this.t("fit");
        this.zoomInput = element("input");
        this.zoomInput.type = "number";
        this.zoomInput.min = "1";
        this.zoomInput.max = "400";
        this.zoomInput.setAttribute("aria-label", this.t("zoom"));
        this.zoomInput.onchange = () => {
            if (this.zoomInput.value.trim())
                this.setZoom(Number(this.zoomInput.value) / 100);
            else
                this.positionCanvas();
        };
        const zoomField = element("div", "zoom-field");
        const stepper = element("div", "zoom-stepper");
        stepper.setAttribute("role", "group");
        stepper.setAttribute("aria-label", this.t("zoom"));
        for (const [key, shape, factor] of [
            ["zoomIn", "triangleUp", 1.25],
            ["zoomOut", "triangleDown", 0.8],
        ] as const) {
            const b = button("", () => this.setZoom(this.zoom * factor));
            b.setAttribute("aria-label", this.t(key));
            b.title = this.t(key);
            b.append(icon(shape));
            stepper.append(b);
        }
        zoomField.append(this.zoomInput, element("span", "zoom-unit", "%"), stepper);
        zoom.append(fit, zoomField);
        bar.append(zoom);
        this.viewport = element("div", "viewport");
        this.viewport.setAttribute("aria-label", this.t("preview"));
        this.stage = element("div", "stage");
        this.canvas = element("div", "artwork-canvas");
        this.canvas.dataset.artworkCanvas = "";
        this.sceneNode = element("div", "scene");
        this.marks = document.createElementNS("http://www.w3.org/2000/svg", "svg");
        this.marks.classList.add("marks");
        this.canvas.append(this.sceneNode, this.marks);
        this.stage.append(this.canvas);
        this.viewport.append(this.stage);
        this.noteActions = element("div", "note-actions");
        this.noteActions.hidden = true;
        for (const [key, shape, action] of [
            ["editNote", "edit", () => this.panel.querySelector("textarea")?.focus()],
            ["deleteNote", "trash", () => this.selectedNoteId ? void this.removeSelectedNote() : this.removeText()],
        ] as const) {
            const b = button("", action, "icon-only");
            b.title = this.t(key);
            b.setAttribute("aria-label", this.t(key));
            b.append(icon(shape));
            this.noteActions.append(b);
        }
        this.viewport.append(this.noteActions);
        bindEditor(this);
        area.append(bar, this.viewport);
        workspace.append(sidebar, area);
        const footer = element("footer", "footer");
        this.statusNode = element("span", "connected");
        this.statusNode.setAttribute("role", "status");
        const footerRight = element("div", "footer-right");
        footerRight.append(element("span", "footer-size", `${this.state.scene.width} × ${this.state.scene.height} px`), this.saveNode);
        const footerLeft = element("div", "footer-left");
        this.hintNode = element("span", "footer-hint");
        this.updateTip();
        footerLeft.append(this.statusNode, this.hintNode);
        footer.append(footerLeft, footerRight);
        app.append(top, workspace, footer);
        this.segmentCleanup.forEach(cleanup => cleanup());
        document.querySelector("#app")!.replaceChildren(app);
        this.renderPanel();
        this.segmentCleanup = [bindSegment(tabs), bindSegment(tools)];
        this.updateStatus();
        this.positionCanvas();
        this.viewportObserver?.disconnect();
        this.viewportObserver = new ResizeObserver(() => {
            if (this.fitToViewport) this.fit();
        });
        this.viewportObserver.observe(this.viewport);
    }
    setTool(tool: Tool): void {
        this.tool = tool;
        if (tool !== "select") {
            this.selectedNoteId = null;
            this.reviewId = null;
        }
        this.compareIds = null;
        if (tool === "point" || tool === "rect")
            this.tab = "notes";
        this.updateToolButtons();
        this.renderPanel();
        void this.drawCanvas();
        drawMarks(this);
    }
    renameArtwork(container: HTMLElement, name: HTMLElement, button: HTMLButtonElement) {
        if (container.querySelector("input")) return;
        const original = this.state.title;
        const input = element("input", "artwork-name-input");
        input.value = original;
        input.maxLength = 200;
        input.setAttribute("aria-label", this.t("artworkName"));
        name.hidden = true;
        button.hidden = true;
        container.prepend(input);
        input.focus();
        input.select();
        let ended = false;
        const finish = async (cancelled = false, restoreFocus = false) => {
            if (ended) return;
            const title = input.value.trim();
            if (!cancelled && !title) {
                this.notify(this.t("emptyName"));
                input.focus();
                return;
            }
            ended = true;
            if (!cancelled && title !== original) {
                try {
                    await this.api.request("title", "PATCH", { expectedTitle: original, title });
                    this.state.title = title;
                    name.textContent = title;
                    name.title = title;
                } catch (e) { this.showError(e); }
            }
            input.remove();
            name.hidden = false;
            button.hidden = false;
            if (restoreFocus) button.focus();
        };
        input.onblur = () => void finish();
        input.onkeydown = e => {
            if (e.isComposing) return;
            if (e.key === "Enter" || e.key === "Escape") {
                e.preventDefault();
                e.stopPropagation();
                void finish(e.key === "Escape", true);
            }
        };
    }
    updateToolButtons(): void {
        document.querySelectorAll<HTMLButtonElement>("[data-tool]").forEach((b) => {
            b.classList.toggle("active", b.dataset.tool === this.tool);
            b.setAttribute("aria-pressed", String(b.dataset.tool === this.tool));
        });
        document.querySelectorAll<HTMLButtonElement>("[data-tab]").forEach((b) => {
            b.classList.toggle("active", b.dataset.tab === this.tab);
            b.setAttribute("aria-selected", String(b.dataset.tab === this.tab));
        });
        document.querySelectorAll<HTMLElement>(".segmented").forEach(updateSegment);
    }
    select(id: string | null): void {
        this.selectedNoteId = null;
        this.selectedId = id;
        if (this.tab !== "notes" || this.selected?.kind === "text" || this.selected?.editable?.length)
            this.tab = "properties";
        this.updateToolButtons();
        this.renderPanel();
        drawMarks(this);
    }
    renderPanel(): void {
        if (this.selectedNote?.handled) {
            this.selectedNoteId = null;
            this.reviewId = null;
        }
        if (this.tab === "notes") this.selectedId = null;
        if (this.tab === "compare" && this.noteActions) this.noteActions.hidden = true;
        const changedTab = this.panel.dataset.tab && this.panel.dataset.tab !== this.tab;
        this.panel.dataset.tab = this.tab;
        this.updateToolButtons();
        this.panel.setAttribute("aria-label", this.t(this.tab));
        renderPanel(this);
        this.updateToolButtons();
        if (changedTab) {
            this.panel.scrollTop = 0;
            reveal(this.panel);
        }
    }
    updateTip() {
        if (!this.hintNode)
            return;
        const text = this.t(this.hintKeys[this.hintIndex]);
        this.hintNode.textContent = text;
        this.hintNode.title = text;
    }
    async drawCanvas(): Promise<void> {
        if (this.tab === "compare") this.noteActions.hidden = true;
        const sequence = ++this.drawId;
        const scene = { ...this.state.scene, layers: this.edits.layers };
        await Promise.all(Object.values(scene.assets).map(async a => {
            this.urls[a.id] = await this.api.asset(a.id);
        }));
        // Image previews must not wait for fonts that no text layer uses.
        const usedFontIds = new Set(scene.layers.flatMap(layer => layer.kind === "text" ? layer.fontIds : []));
        for (const f of scene.fonts.filter(font => usedFontIds.has(font.id))) {
            const family = "wb-" + f.id + "-" + f.sha256.slice(0, 10);
            this.families[f.id] = family;
            if (!this.fonts.has(f.sha256)) {
                const face = new FontFace(family, `url(${await this.api.asset(f.sha256)})`);
                document.fonts.add(await face.load());
                this.fonts.add(f.sha256);
            }
        }
        if (sequence !== this.drawId)
            return;
        if (this.tab === "compare" && this.compareIds) {
            await renderComparison(this);
            return;
        }
        this.viewport.querySelector<HTMLElement>(".compare-stage")?.remove();
        this.stage.hidden = false;
        if (this.reviewId) {
            const v = this.state.versions.find((v) => v.id === this.reviewId);
            if (v) {
                const img = element("img");
                img.src = await this.api.asset(v.image.id);
                img.alt = this.state.title;
                img.style.cssText = `width:${scene.width}px;height:${scene.height}px;display:block`;
                this.sceneNode.replaceChildren(img);
            }
        }
        else if (scene.assets.base)
            mountScene(this.sceneNode, scene, this.urls, this.families);
        else
            this.sceneNode.replaceChildren(element("p", "boot", this.t("noBase")));
        this.canvas.style.width = scene.width + "px";
        this.canvas.style.height = scene.height + "px";
        this.marks.setAttribute("viewBox", `0 0 ${scene.width} ${scene.height}`);
        this.marks.setAttribute("width", String(scene.width));
        this.marks.setAttribute("height", String(scene.height));
        this.positionCanvas();
        drawMarks(this);
    }
    positionCanvas(): void {
        const transform = `translate(calc(-50% + ${this.panX}px),calc(-50% + ${this.panY}px)) scale(${this.zoom})`;
        this.stage.style.transform = transform;
        const comparison = this.viewport.querySelector<HTMLElement>(".compare-stage");
        if (comparison) {
            comparison.style.transform = transform;
            comparison.style.setProperty("--compare-zoom", String(this.zoom));
        }
        this.zoomInput.value = String(Math.round(this.zoom * 100));
        if (this.marks) drawMarks(this);
    }
    setZoom(value: number, fromFit = false): void {
        if (!Number.isFinite(value))
            return;
        this.fitToViewport = fromFit;
        this.zoom = Math.max(0.01, Math.min(4, value));
        this.positionCanvas();
    }
    fit(): void {
        const box = this.viewport.getBoundingClientRect();
        this.panX = 0;
        this.panY = 0;
        const comparison = this.tab === "compare" && this.compareIds;
        const width = this.state.scene.width * (comparison ? 2 : 1) + (comparison ? 48 : 0);
        this.setZoom(Math.min((box.width - 64) / width, (box.height - (comparison ? 100 : 48)) / this.state.scene.height, 1.5), true);
    }
    updateLayer(id: string, patch: Partial<Layer>, remember = false): void {
        if (remember)
            this.remember();
        this.edits = {
            schemaVersion: 1,
            layers: this.edits.layers.map((l) => l.id === id ? { ...l, ...patch } as Layer : l),
        };
        this.pendingLayers = true;
        this.scheduleSave();
        void this.drawCanvas();
    }
    moveLayer(id: string, targetId: string, above: boolean): void {
        if (id === "base" || id === targetId) return;
        const layer = this.edits.layers.find(layer => layer.id === id);
        if (!layer) return;
        const layers = this.edits.layers.filter(layer => layer.id !== id);
        const target = layers.findIndex(layer => layer.id === targetId);
        if (target < 0) return;
        layers.splice(Math.max(1, target + (above ? 1 : 0)), 0, layer);
        if (layers.every((layer, index) => layer.id === this.edits.layers[index].id)) return;
        const positions = new Map([...this.panel.querySelectorAll<HTMLElement>("[data-layer-row]")]
            .map(row => [row.dataset.layerRow!, row.getBoundingClientRect().top]));
        this.remember();
        this.edits = { ...this.edits, layers };
        this.pendingLayers = true;
        this.scheduleSave();
        this.renderPanel();
        if (!reducedMotion()) for (const row of this.panel.querySelectorAll<HTMLElement>("[data-layer-row]")) {
            const before = positions.get(row.dataset.layerRow!);
            const offset = before === undefined ? 0 : before - row.getBoundingClientRect().top;
            if (offset) row.animate([{ transform: `translateY(${offset}px)` }, { transform: "translateY(0)" }],
                { duration: 180, easing: "cubic-bezier(.22,1,.36,1)" });
        }
        void this.drawCanvas();
    }
    toggleLayerVisibility(id: string): void {
        const layer = this.edits.layers.find(layer => layer.id === id);
        if (!layer) return;
        this.updateLayer(id, { visible: layer.visible === false }, true);
        this.renderPanel();
    }
    addText(x: number, y: number): void {
        if (!this.state.scene.fonts.length) {
            this.notify(this.t("fontMissing"));
            return;
        }
        this.remember();
        const s = this.state.scene, size = Math.max(12, Math.min(32, s.height * 0.04)), id = "text-" + crypto.randomUUID();
        x = Math.max(0, Math.min(x, s.width - 20));
        y = Math.max(0, Math.min(y, s.height - 20));
        this.edits.layers.push({
            kind: "text",
            id,
            name: this.t("text"),
            text: this.t("newTextValue"),
            fontIds: [s.fonts[0].id],
            x,
            y,
            width: Math.min(s.width - x, Math.max(100, s.width * 0.3)),
            height: Math.min(s.height - y, size * 3),
            fontSize: size,
            lineHeight: 1.3,
            letterSpacing: 0,
            color: "#243b4c",
            align: "left",
            direction: "ltr",
            lang: this.locale,
        });
        this.selectedId = id;
        this.tool = "select";
        this.tab = "properties";
        this.pendingLayers = true;
        this.scheduleSave();
        this.renderPanel();
        void this.drawCanvas();
        setTimeout(() => this.panel.querySelector("textarea")?.focus(), 0);
    }
    removeText(): void {
        if (this.selected?.kind !== "text" || this.tab === "compare")
            return;
        this.remember();
        this.edits.layers = this.edits.layers.filter((l) => l.id !== this.selectedId);
        this.selectedId = null;
        this.pendingLayers = true;
        this.scheduleSave();
        this.renderPanel();
        void this.drawCanvas();
    }
    setParameter(id: string, value: Scalar): void {
        this.values[id] = value;
        this.pendingParameters.set(id, value);
        this.scheduleSave();
    }
    async chooseFont(layerId: string, fontId: string) {
        try {
            await this.flush();
            if (!this.state.scene.fonts.some(font => font.id === fontId))
                this.state = await this.api.request<ViewState>("fonts", "POST", { id: fontId, expectedRevision: this.state.revision });
            const layer = this.edits.layers.find(layer => layer.id === layerId);
            if (layer?.kind !== "text") return;
            this.remember();
            const fallback = this.state.scene.fonts.find(font => /Noto Sans SC/i.test(font.family))?.id;
            this.updateLayer(layerId, { fontIds: [...new Set([fontId, ...layer.fontIds, ...(fallback ? [fallback] : [])])] });
            this.renderPanel();
        } catch (error) { this.showError(error); this.renderPanel(); }
    }
    scheduleSave(): void {
        this.persistDraft();
        if (this.saveTimer)
            clearTimeout(this.saveTimer);
        if (!this.composing && !this.conflict && !this.layerGesture)
            this.saveTimer = setTimeout(() => {
                void this.flush().catch(() => { });
            }, 300);
        this.updateStatus();
    }
    async flush(): Promise<void> {
        if (this.saveTimer)
            clearTimeout(this.saveTimer);
        this.saveTimer = undefined;
        const work = async () => {
            if (this.conflict)
                throw new ApiError("WB_CONFLICT", 409, "Resolve the external edit first");
            while (this.pending) {
                const layers = this.pendingLayers ? structuredClone(this.edits) : null, parameters = new Map(this.pendingParameters);
                this.pendingLayers = false;
                this.pendingParameters.clear();
                this.saveStatus = "saving";
                this.updateStatus();
                try {
                    for (const [id, value] of parameters) {
                        this.state = await this.api.request<ViewState>("state", "PATCH", {
                            expectedRevision: this.state.revision,
                            kind: "parameter",
                            id,
                            value,
                        });
                    }
                    if (layers)
                        this.state = await this.api.request<ViewState>("state", "PATCH", {
                            expectedRevision: this.state.revision,
                            kind: "layers",
                            edits: layers,
                        });
                    this.saveStatus = "saved";
                    this.persistDraft();
                    this.updateStatus();
                }
                catch (e) {
                    if (layers)
                        this.pendingLayers = true;
                    for (const [id, v] of parameters)
                        if (!this.pendingParameters.has(id))
                            this.pendingParameters.set(id, v);
                    this.saveStatus = "saveFailed";
                    this.conflict = e instanceof ApiError && e?.status === 409;
                    this.persistDraft();
                    this.updateStatus();
                    this.renderPanel();
                    this.showError(e);
                    throw e;
                }
            }
        };
        this.saves = this.saves.catch(() => { }).then(work);
        return this.saves;
    }
    persistDraft(): void {
        const draft = {
            revision: this.state.revision,
            edits: this.edits,
            parameters: Object.fromEntries(this.pendingParameters),
            note: this.noteDraft,
            noteDrafts: Object.fromEntries(this.noteDrafts),
            selectedNoteId: this.selectedNoteId,
        };
        if (!this.pending && !this.noteDirty)
            sessionStorage.removeItem("c2i-draft:" + this.state.artworkId);
        else
            sessionStorage.setItem("c2i-draft:" + this.state.artworkId, JSON.stringify(draft));
    }
    restoreDraft(): void {
        const raw = sessionStorage.getItem("c2i-draft:" + this.state.artworkId);
        if (!raw)
            return;
        try {
            const d = JSON.parse(raw);
            if (d.noteDrafts) {
                this.noteDrafts = new Map<string, NoteDraft>(Object.entries(d.noteDrafts));
                this.selectedNoteId = d.selectedNoteId ?? null;
            } else if (d.note?.shape) {
                this.selectedNoteId = "draft-legacy";
                this.noteDrafts.set(this.selectedNoteId, d.note);
            } else this.noteDraft = d.note ?? { body: "" };
            if (JSON.stringify(d.edits) !== JSON.stringify(this.state.edits) ||
                Object.keys(d.parameters).length) {
                this.edits = d.edits;
                this.pendingLayers = true;
                this.pendingParameters = new Map(Object.entries(d.parameters));
                this.values = { ...this.values, ...d.parameters };
                this.conflict = d.revision !== this.state.revision;
            }
        }
        catch {
            sessionStorage.removeItem("c2i-draft:" + this.state.artworkId);
        }
    }
    noteChanged(): void {
        this.persistDraft();
        drawMarks(this);
    }
    async resolveConflict(reapply: boolean): Promise<void> {
        const latest = await this.api.request<ViewState>("state");
        this.state = latest;
        this.conflict = false;
        if (!reapply) {
            this.edits = structuredClone(latest.edits);
            this.values = { ...latest.values };
            this.pendingLayers = false;
            this.pendingParameters.clear();
        }
        else {
            this.pendingLayers = true;
            await this.flush();
        }
        this.persistDraft();
        this.renderPanel();
        void this.drawCanvas();
        this.updateStatus();
    }
    get saving(): boolean {
        return this.saveStatus === "saving";
    }
    async poll(): Promise<void> {
        if (this.polling || document.hidden || this.pending || this.saving || this.noteGesture || this.layerGesture || this.noteBusy)
            return;
        this.polling = true;
        const revision = this.state.revision;
        try {
            const result = await this.api.state<ViewState>(this.etag);
            this.online = true;
            // A save or local edit may have begun while this GET was in flight.
            // Its older response cannot establish an external conflict or replace local input.
            if (this.pending || this.saving || this.noteGesture || this.layerGesture || this.noteBusy || this.state.revision !== revision)
                return;
            this.etag = result.etag;
            if (result.value) {
                const notesChanged = JSON.stringify(this.state.notes) !== JSON.stringify(result.value.notes);
                this.state = result.value!;
                this.edits = structuredClone(result.value.edits);
                this.values = { ...result.value.values };
                if (notesChanged || !this.panel.contains(document.activeElement))
                    this.renderPanel();
                void this.drawCanvas();
            }
        }
        catch {
            this.online = false;
        }
        finally {
            this.polling = false;
            this.updateStatus();
        }
    }
    async runUpdate(): Promise<Version> {
        if (this.updateStartedAt) throw new ApiError("WB_BUSY", 409, this.t("updating"));
        this.updateStartedAt = Date.now();
        const timer = setInterval(() => this.updateStatus(), 1000);
        this.updateStatus();
        let activeJobId = null;
        try {
            await this.flush();
            const reply = await this.api.request<{ jobId: string }>("render", "POST", { expectedRevision: this.state.revision });
            const jobId = reply.jobId;
            activeJobId = jobId;
            this.jobId = jobId;
            this.updateStatus();
            for (;;) {
                await new Promise((r) => setTimeout(r, 1000));
                const job = await readUpdateJob(this.api, jobId);
                if (job.status === "succeeded") {
                    const latest = await this.api.request<ViewState>("state");
                    this.state = latest;
                    if (!this.pending) {
                        this.edits = structuredClone(latest.edits);
                        this.values = { ...latest.values };
                    }
                    await this.drawCanvas();
                    this.renderPanel();
                    return latest.versions.find((v) => v.id === job.versionId)!;
                }
                if (job.status === "cancelled")
                    throw new ApiError("WB_CANCELLED", 409, "Update cancelled");
                if (job.status === "failed")
                    throw new ApiError(job.error?.code ?? "WB_FAILED", 500, job.error?.message ?? "Preview cancelled");
            }
        }
        catch (e) {
            this.showError(e);
            throw e;
        }
        finally {
            clearInterval(timer);
            this.updateStartedAt = null;
            if (this.jobId === activeJobId) this.jobId = null;
            this.updateStatus();
        }
    }
    async saveNote(): Promise<void> {
        if (!this.noteDraft.shape || !this.noteDraft.body.trim() || this.noteBusy)
            return;
        const id = this.selectedNoteId;
        const draft = structuredClone(this.noteDraft);
        const saved = this.selectedNote;
        if (saved) {
            await this.mutateNote("notes/" + saved.id, "PATCH", { expectedNote: draft.expectedNote ?? saved, body: draft.body, shape: draft.shape }, id);
            return;
        }
        if (this.reviewId) return;
        try {
            await this.flush();
            if (draft.revision && draft.revision !== this.state.revision) {
                this.notify(this.t("noteFrameChanged"));
                return;
            }
            await this.mutateNote("notes", "POST", {
                expectedRevision: this.state.revision,
                body: draft.body,
                shape: draft.shape,
                ...(this.selectedId ? { objectId: this.selectedId } : {}),
            }, id);
        }
        catch (e) {
            this.showError(e);
        }
    }
    async mutateNote(route: string, method: string, request: unknown, id: string | null, keepDraft = false, record = true) {
        if (this.noteBusy) return;
        this.noteBusy = true;
        this.updateStatus();
        try {
            const reply = await this.api.request<(Note & { changeId: string }) | NoteChange>(route, method, request);
            const result: NoteChange = route === "notes" ? { changeId: reply.changeId, note: reply as Note } : reply as NoteChange;
            const previousSaved = this.state.notes.find(n => n.id === id);
            const previousDraft = this.noteDrafts.get(id ?? "scratch");
            this.state = await this.api.request<ViewState>("state");
            if (!keepDraft || !result.note) this.noteDrafts.delete(id ?? "scratch");
            else if (result.note && previousDraft) this.noteDrafts.set(result.note.id, {
                ...previousDraft,
                body: previousSaved && previousDraft.body !== previousSaved.body ? previousDraft.body : result.note.body,
                shape: structuredClone(result.note.shape),
                expectedNote: structuredClone(result.note),
            });
            if (record && result.changeId) {
                this.undoStack = this.undoStack.filter(entry => entry.kind !== "draft" || entry.id !== id);
                this.undoStack.push({ kind: "note", changeId: result.changeId, noteId: result.note?.id ?? id });
                this.redoStack = [];
            }
            this.selectedNoteId = result.note?.id ?? null;
            this.selectedId = null;
            this.reviewId = null;
            if (result.note) {
                const note = result.note;
                const view = this.state.versions.find(v => v.id === note.viewId);
                if (view?.editRevision !== this.state.revision) this.reviewId = result.note.viewId;
            }
            this.persistDraft();
            return result;
        } catch (e) { this.showError(e); }
        finally {
            this.noteBusy = false;
            this.renderPanel();
            void this.drawCanvas();
            this.updateStatus();
        }
    }
    async commitNoteShape() {
        const note = this.selectedNote;
        if (!note) return;
        await this.mutateNote("notes/" + note.id, "PATCH", { expectedNote: this.noteDraft.expectedNote ?? note, body: note.body, shape: structuredClone(this.noteDraft.shape) }, note.id, true);
    }
    async removeSelectedNote() {
        const id = this.selectedNoteId;
        if (!id || this.noteBusy || this.compareIds || this.tab === "compare") return;
        const saved = this.selectedNote;
        if (saved) {
            const result = await this.mutateNote("notes/" + id, "DELETE", { expectedNote: saved }, id);
            if (result) this.notify(this.t("noteDeleted"));
        } else {
            this.rememberDraft(id);
            this.noteDrafts.delete(id ?? "scratch");
            this.selectedNoteId = null;
            this.noteChanged();
            this.renderPanel();
        }
    }
    async copyHandoff(): Promise<void> {
        const text = formatHandoff(this.state, this.locale);
        try {
            await navigator.clipboard.writeText(text);
            this.notify(this.t("handoffDone"));
        }
        catch {
            this.notify(this.t("copyFailed") + "\n" + text);
        }
    }
    async undo(): Promise<void> {
        if (this.noteBusy || this.noteGesture) return;
        const target = this.undoStack.pop();
        if (!target)
            return;
        if (target.kind === "note") {
            const result = await this.mutateNote("note-changes/" + target.changeId + "/undo", "POST", undefined, target.noteId, true, false);
            if (result) this.redoStack.push({ kind: "note", changeId: result.changeId, noteId: target.noteId });
            else this.undoStack.push(target);
            return;
        }
        this.redoStack.push(target.kind === "draft" ? { kind: "draft", id: target.id, draft: structuredClone(this.noteDrafts.get(target.id) ?? null) } : this.snapshot());
        await this.applyHistory(target);
    }
    async redo(): Promise<void> {
        if (this.noteBusy || this.noteGesture) return;
        const target = this.redoStack.pop();
        if (!target)
            return;
        if (target.kind === "note") {
            const result = await this.mutateNote("note-changes/" + target.changeId + "/undo", "POST", undefined, target.noteId, true, false);
            if (result) this.undoStack.push({ kind: "note", changeId: result.changeId, noteId: target.noteId });
            else this.redoStack.push(target);
            return;
        }
        this.undoStack.push(target.kind === "draft" ? { kind: "draft", id: target.id, draft: structuredClone(this.noteDrafts.get(target.id) ?? null) } : this.snapshot());
        await this.applyHistory(target);
    }
    async applyHistory(target: ArtworkHistory | Extract<HistoryEntry, { kind: "draft" }>): Promise<void> {
        if (target.kind === "draft") {
            if (target.draft) this.noteDrafts.set(target.id, structuredClone(target.draft));
            else this.noteDrafts.delete(target.id);
            this.selectedNoteId = target.draft?.shape ? target.id : null;
            this.noteChanged();
            this.renderPanel();
            return;
        }
        for (const [id, value] of Object.entries(target.parameters))
            if (this.values[id] !== value)
                this.pendingParameters.set(id, value);
        this.edits = structuredClone(target.edits);
        this.values = { ...target.parameters };
        this.pendingLayers = true;
        if (!this.edits.layers.some((l) => l.id === this.selectedId))
            this.selectedId = null;
        this.scheduleSave();
        this.renderPanel();
        await this.drawCanvas();
    }
    keydown(e: KeyboardEvent): void {
        if (e.isComposing ||
            this.composing ||
            e.target instanceof HTMLInputElement ||
            e.target instanceof HTMLTextAreaElement ||
            e.target instanceof HTMLSelectElement)
            return;
        if (this.noteGesture || this.layerGesture) return;
        if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "z") {
            e.preventDefault();
            void (e.shiftKey ? this.redo() : this.undo());
            return;
        }
        if (e.key === "Escape") {
            this.tool = "select";
            this.selectedId = null;
            this.selectedNoteId = null;
            this.noteChanged();
            this.renderPanel();
        }
        else if (e.key === "Delete" || e.key === "Backspace") {
            if (this.selectedNoteId) {
                e.preventDefault();
                void this.removeSelectedNote();
            }
            else if (this.selected?.kind === "text") {
                e.preventDefault();
                this.removeText();
            }
        }
        else if (e.key.toLowerCase() === "v")
            this.setTool("select");
        else if (e.key.toLowerCase() === "t")
            this.setTool("text");
        else if (e.key.toLowerCase() === "c")
            this.setTool("point");
    }
    updateStatus(): void {
        if (!this.saveNode)
            return;
        this.saveNode.dataset.status = this.saveStatus;
        this.saveNode.replaceChildren(icon(this.saveStatus === "saved"
            ? "saved"
            : this.saveStatus === "saving"
                ? "saving"
                : "warning"), element("span", "", this.t(this.saveStatus)));
        this.statusNode.textContent = this.t(this.online ? "ready" : "offline");
        this.statusNode.classList.toggle("connected", this.online);
        const updating = !!this.updateStartedAt || !!this.jobId;
        const elapsed = this.updateStartedAt ? Math.floor((Date.now() - this.updateStartedAt) / 1000) : 0;
        this.updateButton.replaceChildren(icon("refresh"), element("span", "", this.t(updating ? "updating" : "update") + (updating && elapsed ? ` · ${elapsed}s` : "")));
        this.updateButton.classList.toggle("is-updating", updating);
        this.updateButton.setAttribute("aria-busy", String(updating));
        this.updateButton.title = updating ? this.t("updateWork") : "";
        this.updateButton.disabled = updating || this.conflict;
        this.cancelButton.hidden = !this.jobId;
        document.querySelectorAll<HTMLButtonElement>(".preview-actions button").forEach((b, index) => { if (index < 2) b.disabled = this.noteBusy; });
        this.noteActions?.querySelectorAll<HTMLButtonElement>("button").forEach(b => b.disabled = this.noteBusy);
        if (this.noteBusy) this.panel.querySelector("[data-note-save]")?.setAttribute("disabled", "");
    }
    notify(text: string): void {
        document.querySelector(".toast")?.remove();
        const node = element("div", "toast", text);
        node.setAttribute("role", "status");
        document.body.append(node);
        setTimeout(() => node.remove(), 6500);
    }
    showError(error: unknown): void {
        const e = error as Partial<ApiError> | null;
        const code = e instanceof ApiError ? e.code : "";
        const diagnostic = { time: new Date().toISOString(), code: code || e?.name || "Error", message: e?.message ?? String(e), status: e?.status, jobId: this.jobId };
        console.error("code2image workbench", diagnostic);
        try { sessionStorage.setItem("c2i-last-error", JSON.stringify(diagnostic)); } catch { }
        if (["WB_JOB_LOST", "WB_JOB_INTERRUPTED", "WB_CANCELLED"].includes(code)) {
            this.notify(this.t(code === "WB_CANCELLED" ? "updateCancelled" : code === "WB_JOB_LOST" ? "updateStatusLost" : "updateInterrupted"));
            return;
        }
        if (code === "WB_FORBIDDEN" || code === "WB_UNAUTHORIZED" || e?.status === 403 || e?.status === 401) {
            this.notify(this.t(code === "WB_UNAUTHORIZED" || e?.status === 401 ? "unauthorized" : "forbidden"));
            return;
        }
        if (e instanceof ApiError && !["WB_CONFLICT", "WB_PREREQUISITE", "WB_FONT_MISSING"].includes(code)) {
            this.notify(this.t("error") + " · " + e.message);
            return;
        }
        this.notify(this.t(code === "WB_CONFLICT"
            ? "conflict"
            : code === "WB_PREREQUISITE"
                ? "prerequisite"
                : code === "WB_FONT_MISSING"
                    ? "fontMissing"
                    : "error") + (!code && e?.message ? " · " + e.message : ""));
    }
}
const app = new WorkbenchApp();
void app.start().catch((e) => {
    document.documentElement.lang = app.locale;
    document.documentElement.removeAttribute("data-loading");
    document.querySelector("#app")!.removeAttribute("aria-busy");
    const message = e instanceof ApiError && (e.status === 401 || e.status === 403)
        ? app.t(e.status === 401 ? "unauthorized" : "forbidden")
        : app.t("error") + " · " + e.message;
    document
        .querySelector("#app")!
        .replaceChildren(element("p", "boot", message));
});
