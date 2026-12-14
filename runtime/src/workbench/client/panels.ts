import type { WorkbenchApp } from "./main.js";
import type { Layer, Scalar } from "../model.js";
import { icon } from "./icons.js";
import { element, button, field, option } from "./dom.js";
import { colorControl } from "./color-picker.js";
import { bindLayerOrder } from "./layer-order.js";
export function renderPanel(app: WorkbenchApp): void {
    const panel = app.panel;
    // Retain the toolbar during tool changes so its sliding indicator keeps
    // its previous rendered position and its transition is not interrupted.
    if (app.tab === "notes" && app.toolDock.parentElement === panel) {
        for (const child of [...panel.childNodes] as const) if (child !== app.toolDock) child.remove();
    } else panel.replaceChildren();
    panel.setAttribute("aria-label", app.t(app.tab));
    if (app.conflict) {
        const box = element("div", "conflict-box", app.t("conflict"));
        box.append(button(app.t("reload"), () => app.resolveConflict(false)), button(app.t("reapply"), () => app.resolveConflict(true)));
        panel.append(box);
    }
    if (app.tab === "properties")
        properties(app);
    else if (app.tab === "parameters")
        parameters(app);
    else if (app.tab === "notes")
        notes(app);
    else
        compare(app);
}
function properties(app: WorkbenchApp): void {
    const p = app.panel, l = app.selected;
    p.append(element("h2", "", app.t("layers")));
    const list = element("div", "layer-list");
    for (const layer of [...app.edits.layers].reverse()) {
        const visible = layer.visible !== false;
        const name = layer.kind === "text" ? layer.text || layer.name : layer.name;
        const row = element("div", "layer-row" + (visible ? "" : " is-hidden"));
        row.dataset.layerRow = layer.id;
        const drag = button("", () => {}, "icon-only layer-drag");
        drag.disabled = layer.id === "base";
        drag.title = app.t(drag.disabled ? "fixedBase" : "reorderLayer") + ": " + name;
        drag.setAttribute("aria-label", drag.title);
        drag.append(icon("grip"));
        const b = button("", () => app.select(layer.id), "layer-select" + (layer.id === app.selectedId ? " active" : ""));
        b.append(icon(layer.kind === "text" ? "text" : "image"), element("span", "", name));
        const toggle = button("", () => app.toggleLayerVisibility(layer.id), "icon-only layer-visibility");
        toggle.title = app.t(visible ? "hideLayer" : "showLayer") + ": " + name;
        toggle.setAttribute("aria-label", toggle.title);
        toggle.setAttribute("aria-pressed", String(visible));
        toggle.append(icon(visible ? "eye" : "eyeOff"));
        row.append(drag, b, toggle);
        list.append(row);
    }
    p.append(list);
    bindLayerOrder(app, list);
    if (l?.kind === "text") {
        const content = element("textarea");
        content.value = l.text;
        content.onfocus = () => app.remember();
        content.addEventListener("compositionstart", () => {
            app.composing = true;
        });
        content.addEventListener("compositionend", () => {
            app.composing = false;
            app.updateLayer(l.id, { text: content.value });
        });
        content.oninput = (e) => {
            if (!e.isComposing && !app.composing)
                app.updateLayer(l.id, { text: content.value });
        };
        p.append(field(app.t("content"), content));
        const fonts = element("select");
        const artworkFonts = element("optgroup"), commonFonts = element("optgroup");
        artworkFonts.label = app.t("artworkFonts");
        commonFonts.label = app.t("commonFonts");
        const registered = app.state.scene.fonts;
        const used = new Set(app.edits.layers.flatMap(layer => layer.kind === "text" ? layer.fontIds : []));
        for (const font of registered)
            (used.has(font.id) ? artworkFonts : commonFonts).append(option(font.id, font.family));
        for (const font of app.fontChoices.available.filter(font => !registered.some(existing => existing.id === font.id)))
            (font.artwork ? artworkFonts : commonFonts).append(option(font.id, font.family));
        fonts.append(artworkFonts);
        if (commonFonts.children.length) fonts.append(commonFonts);
        fonts.value = l.fontIds[0];
        fonts.onchange = () => { fonts.disabled = true; void app.chooseFont(l.id, fonts.value); };
        p.append(field(app.t("font"), fonts));
        const row = element("div", "fields-2");
        row.append(numberField(app, app.t("size"), l.fontSize, 1, 4096, (v) => app.updateLayer(l.id, { fontSize: v })), colorField(app, l));
        p.append(row);
        const row2 = element("div", "fields-2");
        row2.append(numberField(app, app.t("lineHeight"), l.lineHeight, 0.5, 10, (v) => app.updateLayer(l.id, { lineHeight: v }), 0.1), numberField(app, app.t("letterSpacing"), l.letterSpacing, -100, 100, (v) => app.updateLayer(l.id, { letterSpacing: v }), 0.1));
        p.append(row2);
        const align = element("select");
        for (const [v, key] of [
            ["left", "left"],
            ["center", "center"],
            ["right", "right"],
        ] as const)
            align.append(option(v, app.t(key)));
        align.value = l.align;
        align.onchange = () => app.updateLayer(l.id, { align: align.value as "left" | "center" | "right" }, true);
        p.append(field(app.t("align"), align));
        const direction = element("select");
        direction.append(option("ltr", "LTR"), option("rtl", "RTL"));
        direction.value = l.direction;
        direction.onchange = () => app.updateLayer(l.id, { direction: direction.value as "ltr" | "rtl" }, true);
        const lang = element("input");
        lang.value = l.lang;
        lang.onfocus = () => app.remember();
        lang.onchange = () => app.updateLayer(l.id, { lang: lang.value });
        p.append(field(app.t("direction"), direction), field(app.t("lang"), lang));
    }
    else if (l?.kind === "image" && !l.editable.length)
        p.append(element("p", "muted", app.t("locked")));
}
function numberField(app: WorkbenchApp, label: string, value: number, min: number, max: number, change: (value: number) => void, step = 1): HTMLLabelElement {
    const input = element("input");
    input.type = "number";
    input.value = String(value);
    input.min = String(min);
    input.max = String(max);
    input.step = String(step);
    input.onfocus = () => app.remember();
    input.oninput = () => {
        if (input.value &&
            input.validity.valid &&
            Number.isFinite(Number(input.value)))
            change(Number(input.value));
    };
    return field(label, input);
}
function colorField(app: WorkbenchApp, l: Extract<Layer, { kind: "text" }>): HTMLLabelElement {
    const input = colorControl(app, l.color, value => app.updateLayer(l.id, { color: value }), app.t("color"));
    return field(app.t("color"), input);
}
function parameters(app: WorkbenchApp): void {
    const p = app.panel;
    p.append(element("h2", "", app.t("parameters")));
    if (!app.state.bindings.length) {
        p.append(element("p", "muted", app.t("noParams")));
        return;
    }
    p.append(element("p", "muted parameter-hint", app.t("needsRender")));
    for (const b of app.state.bindings) {
        let input;
        if (b.type === "enum") {
            const select = element("select");
            for (const value of b.options ?? [])
                select.append(option(JSON.stringify(value), String(value)));
            select.value = JSON.stringify(app.values[b.id]);
            select.onchange = () => app.setParameter(b.id, JSON.parse(select.value));
            input = select;
        }
        else if (b.type === "color") {
            input = colorControl(app, String(app.values[b.id]), value => app.setParameter(b.id, value), b.label[app.locale]);
        }
        else {
            const node = element("input");
            node.type =
                b.type === "boolean"
                    ? "checkbox"
                    : b.type === "number"
                        ? "number"
                        : "text";
            if (b.type === "boolean")
                node.checked = !!app.values[b.id];
            else
                node.value = String(app.values[b.id]);
            if (b.min !== undefined)
                node.min = String(b.min);
            if (b.max !== undefined)
                node.max = String(b.max);
            node.step = String(b.step ?? "any");
            node.oninput = (e) => {
                if (e.isComposing ||
                    app.composing ||
                    !node.validity.valid)
                    return;
                app.setParameter(b.id, b.type === "boolean"
                    ? node.checked
                    : b.type === "number"
                        ? Number(node.value)
                        : node.value);
            };
            node.addEventListener("compositionstart", () => {
                app.composing = true;
            });
            node.addEventListener("compositionend", () => {
                app.composing = false;
                app.setParameter(b.id, node.value);
            });
            input = node;
        }
        input.onfocus = () => app.remember();
        const f = field(b.label[app.locale], input);
        p.append(f);
    }
}
function notes(app: WorkbenchApp): void {
    const p = app.panel;
    const heading = element("h2", "", app.t("notes"));
    if (app.toolDock.parentElement === p) p.insertBefore(heading, app.toolDock);
    else p.append(heading, app.toolDock);
    p.append(element("p", "muted", app.t("noteHint")));
    const content = element("textarea");
    content.value = app.noteDraft.body;
    const save = button(app.t(app.selectedNote ? "updateNote" : "saveNote"), () => app.saveNote(), "primary");
    save.dataset.noteSave = "";
    save.disabled =
        !app.noteDraft.shape || !app.noteDraft.body.trim() || (app.reviewId && !app.selectedNote) || app.noteBusy;
    content.onfocus = () => app.rememberDraft(app.selectedNoteId ?? "scratch");
    content.oninput = () => {
        app.noteDraft.body = content.value;
        app.noteChanged();
        save.disabled =
            !app.noteDraft.shape || !content.value.trim() || (app.reviewId && !app.selectedNote) || app.noteBusy;
    };
    const actions = element("div", "note-form-actions");
    const handoff = button(app.t("handoff"), () => app.copyHandoff(), "handoff-button");
    handoff.prepend(icon("copy"));
    actions.append(save, handoff);
    p.append(field(app.t("noteBody"), content), actions);
    const list = element("div", "note-list");
    const allNotes = [...app.pendingNotes, ...app.unsavedNotes];
    if (!allNotes.length)
        list.append(element("p", "muted", app.t("noNotes")));
    for (const [i, note] of allNotes.entries()) {
        const b = button("", () => app.selectNote(note.id), "note-card" + (note.id === app.selectedNoteId ? " active" : ""));
        const draft = app.noteDrafts.get(note.id);
        b.dataset.noteId = note.id;
        b.append(element("span", "", `${i + 1} · ${draft?.body || note.body || app.t("newNote")}`), element("span", "muted", note.id.startsWith("draft-") ? app.t("noteUnsaved") : note.handled
            ? app.t("handled")
            : note.shape.kind === "point"
                ? app.t("point")
                : app.t("region")));
        list.append(b);
    }
    p.append(list);
}
function compare(app: WorkbenchApp): void {
    const p = app.panel, versions = app.state.versions.filter((v) => v.kind === "rendered");
    p.append(element("h2", "", app.t("compare")));
    if (versions.length < 2) {
        p.append(element("p", "muted", app.t("needVersions")));
        return;
    }
    app.compareIds ??= [versions.at(-2)!.id, versions.at(-1)!.id];
    for (const [index, key] of [
        [0, "compareLeft"],
        [1, "compareRight"],
    ] as const) {
        const select = element("select");
        for (const [i, v] of versions.entries())
            select.append(option(v.id, "v" +
                String(i + 1).padStart(2, "0") +
                " · " +
                new Date(v.createdAt).toLocaleTimeString(app.locale === "zh" ? "zh-CN" : "en-US")));
        select.value = app.compareIds![index];
        select.onchange = () => {
            app.compareIds![index] = select.value;
            void app.drawCanvas();
        };
        p.append(field(app.t(key), select));
    }
    p.append(button(app.t("returnNotes"), () => {
        app.selectedNoteId = null;
        app.reviewId = null;
        app.tab = "notes";
        app.setTool("select");
    }));
}
