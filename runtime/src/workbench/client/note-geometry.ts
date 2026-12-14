import type { NoteShape } from "../model.js";
const clamp = (value: number, min: number, max: number) => Math.max(min, Math.min(max, value));
export function moveNote<T extends NoteShape>(shape: T, dx: number, dy: number): T {
    return { ...shape, x: clamp(shape.x + dx, 0, 1 - (shape.kind === "rect" ? shape.width : 0)), y: clamp(shape.y + dy, 0, 1 - (shape.kind === "rect" ? shape.height : 0)) };
}
export function resizeNote(shape: Extract<NoteShape, { kind: "rect" }>, handle: string, dx: number, dy: number, minWidth: number, minHeight: number): Extract<NoteShape, { kind: "rect" }> {
    let left = shape.x, top = shape.y, right = shape.x + shape.width, bottom = shape.y + shape.height;
    if (handle.includes("w")) left = clamp(left + dx, 0, right - minWidth);
    if (handle.includes("e")) right = clamp(right + dx, left + minWidth, 1);
    if (handle.includes("n")) top = clamp(top + dy, 0, bottom - minHeight);
    if (handle.includes("s")) bottom = clamp(bottom + dy, top + minHeight, 1);
    return { kind: "rect", x: left, y: top, width: right - left, height: bottom - top };
}
