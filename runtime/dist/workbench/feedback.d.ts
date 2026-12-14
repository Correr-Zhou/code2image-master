import type { HostOptions, Note, NoteShape } from "./model.js";
export declare function updateNote(root: string, id: string, request: {
    expectedNote: Note;
    body: string;
    shape: NoteShape;
}): Promise<{
    changeId: string;
    note: Note | null;
} | {
    changeId: null;
    note: Note;
}>;
export declare function deleteNote(root: string, id: string, request: {
    expectedNote: Note;
}): Promise<{
    changeId: string;
    note: Note | null;
}>;
export declare function reverseNoteChange(root: string, changeId: string): Promise<{
    changeId: string;
    note: Note | null;
}>;
export declare function saveNote(root: string, request: {
    expectedRevision: string;
    body: string;
    shape: NoteShape;
    objectId?: string;
}, host: HostOptions): Promise<Note>;
export declare function listNotes(root: string, pendingOnly: boolean): Promise<Note[]>;
export declare function markHandled(root: string, ids: string[], versionId: string): Promise<void>;
