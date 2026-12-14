import type { NoteShape } from "../model.js";
export declare function moveNote<T extends NoteShape>(shape: T, dx: number, dy: number): T;
export declare function resizeNote(shape: Extract<NoteShape, {
    kind: "rect";
}>, handle: string, dx: number, dy: number, minWidth: number, minHeight: number): Extract<NoteShape, {
    kind: "rect";
}>;
