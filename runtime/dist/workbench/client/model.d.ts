import type { EditDoc, Scalar, NoteShape, Note } from "../model.js";
export type Tool = "select" | "text" | "point" | "rect";
export type Tab = "properties" | "parameters" | "notes" | "compare";
export type SaveStatus = "saved" | "saving" | "saveFailed";
export interface NoteDraft {
    body: string;
    shape?: NoteShape;
    revision?: string;
    expectedNote?: Note;
    handled?: Note["handled"];
}
export interface Draft {
    revision: string;
    edits: EditDoc;
    parameters: Record<string, Scalar>;
    note?: NoteDraft;
    noteDrafts?: Record<string, NoteDraft>;
    selectedNoteId?: string | null;
}
export interface ArtworkHistory {
    kind?: undefined;
    edits: EditDoc;
    parameters: Record<string, Scalar>;
}
export interface DraftHistory {
    kind: "draft";
    id: string;
    draft: NoteDraft | null;
}
export interface NoteHistory {
    kind: "note";
    changeId: string;
    noteId: string | null;
}
export type HistoryEntry = ArtworkHistory | DraftHistory | NoteHistory;
export interface NoteChange {
    changeId: string;
    note?: Note;
}
export interface FontChoices {
    registered: {
        id: string;
        family: string;
    }[];
    available: {
        id: string;
        family: string;
        artwork: boolean;
    }[];
}
export interface UpdateJob {
    status: "queued" | "running" | "succeeded" | "cancelled" | "failed";
    versionId?: string;
    error?: {
        code: string;
        message: string;
    };
}
