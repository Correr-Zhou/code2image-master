import type { WorkbenchApp } from "./main.js";
import { element, button, field, option } from "./dom.js";
import { showDialog, dismissDialog, reveal } from "./motion.js";
import { icon } from "./icons.js";
export async function renderComparison(app: WorkbenchApp): Promise<void> {
    app.noteActions.hidden = true;
    const ids = app.compareIds;
    const sequence = app.drawId;
    if (!ids)
        return;
    const group = element("div", "compare-stage");
    group.style.width = (app.state.scene.width * 2 + 48) + "px";
    group.style.height = app.state.scene.height + "px";
    for (const [index, id] of ids.entries()) {
        const v = app.state.versions.find((v) => v.id === id);
        if (!v)
            continue;
        const frame = element("figure", "compare-frame"), img = element("img");
        img.src = await app.api.asset(v.image.id);
        img.alt = app.state.title;
        frame.append(img, element("figcaption", "", app.t(index === 0 ? "compareLeft" : "compareRight") +
            " · " +
            new Date(v.createdAt).toLocaleTimeString(app.locale === "zh" ? "zh-CN" : "en-US")));
        group.append(frame);
    }
    if (app.tab !== "compare" || sequence !== app.drawId || ids !== app.compareIds) return;
    app.viewport.querySelector(".compare-stage")?.remove();
    app.stage.hidden = true;
    app.viewport.append(group);
    app.positionCanvas();
}
export function exportDialog(app: WorkbenchApp): void {
    if (document.querySelector(".dialog")) return;
    const dialog = element("dialog", "dialog"), title = element("h2", "", app.t("exportTitle"));
    dialog.append(title);
    if (app.dirty)
        dialog.append(element("p", "", app.t("exportHint")));
    const format = element("select");
    format.append(option("png", "PNG"), option("source", app.t("source")));
    dialog.append(field(app.t("format"), format));
    const progress = element("div", "export-progress");
    progress.hidden = true;
    progress.setAttribute("role", "status");
    progress.setAttribute("aria-live", "polite");
    progress.setAttribute("aria-atomic", "true");
    const progressIcon = element("span", "export-progress-icon");
    progressIcon.append(icon("refresh"));
    const progressText = element("div", "export-progress-text");
    const progressTitle = element("strong");
    progressText.append(progressTitle, element("p", "", app.t("exportPreparingHint")));
    progress.append(progressIcon, progressText);
    dialog.append(progress);
    const actions = element("div", "dialog-actions");
    let busy = false;
    const perform = async (update: boolean) => {
        if (busy) return;
        busy = true;
        const buttons = [...actions.querySelectorAll("button")].map(button => ({ button, disabled: button.disabled }));
        buttons.forEach(({ button }) => button.disabled = true);
        format.disabled = true;
        actions.setAttribute("aria-busy", "true");
        progressTitle.textContent = app.t(format.value === "source" ? "exportPreparingZip" : "exportPreparingPng");
        progress.hidden = false;
        reveal(progress);
        try {
            let version = app.state.latestVersionId;
            if (update)
                version = (await app.runUpdate()).id;
            if (!version)
                return;
            const result = await app.api.request<{ downloadId: string; name: string }>("export", "POST", { versionId: version, format: format.value });
            await app.api.download(result.downloadId, result.name);
            await dismissDialog(dialog);
        }
        catch (e) {
            app.showError(e);
        }
        finally {
            busy = false;
            buttons.forEach(({ button, disabled }) => button.disabled = disabled);
            format.disabled = false;
            actions.removeAttribute("aria-busy");
            progress.hidden = true;
        }
    };
    if (app.dirty || !app.state.latestVersionId)
        actions.append(button(app.t("updateExport"), () => perform(true), "primary"));
    const old = button(app.t("oldExport"), () => perform(false), app.dirty ? "" : "primary");
    old.disabled = !app.state.latestVersionId;
    actions.append(old, button(app.t("cancel"), () => dismissDialog(dialog)));
    dialog.append(actions);
    dialog.oncancel = event => { event.preventDefault(); if (!busy) void dismissDialog(dialog); };
    document.body.append(dialog);
    showDialog(dialog);
}
