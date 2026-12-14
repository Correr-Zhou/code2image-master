import type { ViewState, Locale } from "../model.js";
export function formatHandoff(state: ViewState, locale: Locale) {
    const notes = state.notes.filter(note => !note.handled);
    const zh = locale === "zh";
    const percent = (value: number) => `${(value * 100).toFixed(1)}%`;
    const lines = zh ? [
        "# 作品修改任务", "", `作品名称：${state.title}`, `作品标识：${state.artworkId}`, "",
        "请依据以下已保存、尚未处理的批注修改作品。先使用工作台 feedback 命令读取批注及其对应快照，核对版本、位置和上下文，再执行修改。", "",
        "## 修改要求", "",
    ] : [
        "# Artwork revision request", "", `Artwork: ${state.title}`, `Artwork ID: ${state.artworkId}`, "",
        "Revise the artwork using the saved, unhandled notes below. First use the workbench feedback command to read each note and its snapshot, and confirm the version, location and context.", "",
        "## Requested changes", "",
    ];
    for (const [index, note] of notes.entries()) {
        const shape = note.shape;
        const position = shape.kind === "point"
            ? `${zh ? "点位置" : "Point"}: X ${percent(shape.x)}, Y ${percent(shape.y)}`
            : `${zh ? "区域" : "Region"}: X ${percent(shape.x)}, Y ${percent(shape.y)}, W ${percent(shape.width)}, H ${percent(shape.height)}`;
        lines.push(`${index + 1}. ${note.body.trim().replace(/\n/g, "\n   ")}`,
            `   ${zh ? "批注标识" : "Note ID"}: ${note.id}`,
            `   ${zh ? "参考快照" : "Reference snapshot"}: ${note.viewId} · ${note.imageSize.width} × ${note.imageSize.height} px`,
            `   ${position}`, "");
    }
    if (!notes.length) lines.push(zh ? "暂无待处理的已保存批注。请先保存修改要求，再生成交接说明。" : "There are no saved, unhandled notes. Save the requested changes before generating a handoff.", "");
    return lines.join("\n");
}
