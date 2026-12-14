import { randomUUID } from "node:crypto";
import type { HostOptions, Note, NoteShape, Version } from "./model.js";
import { atomic, digest, json, validId, withLock } from "./io.js";
import { object, text, invalid } from "./manifest.js";
import { captureReview } from "./versions.js";
import { ArtworkError } from "../errors.js";

function validateNote(body: string, s: NoteShape): void {
  text(body, 10000);
  if (!body.trim()) invalid("Note is empty");
  object(s, s?.kind === "point" ? ["kind", "x", "y"] : ["kind", "x", "y", "width", "height"]);
  if (!["point", "rect"].includes(s.kind) || Object.entries(s).some(([k, v]) => k !== "kind" && (typeof v !== "number" || !Number.isFinite(v) || v < 0 || v > 1)))
    invalid("Invalid normalized note coordinates");
  if (s.kind === "rect" && (!s.width || !s.height || s.x + s.width > 1 + 1e-10 || s.y + s.height > 1 + 1e-10))
    invalid("Note region outside artwork");
}
interface NoteChange { before: Note | null; after: Note | null; index: number }
async function writeChange(root: string, notes: Note[], before: Note | null, after: Note | null, index: number, changeId: string = randomUUID()) {
  // Write the reversible record first. A failed notes write cannot be undone because
  // reverseNoteChange checks that the committed note equals the record's after state.
  await atomic(root, `.workbench/note-history/${validId(changeId)}.json`, { before, after, index });
  if (before) notes.splice(notes.findIndex(n => n.id === before.id), 1);
  if (after) notes.splice(Math.min(index, notes.length), 0, after);
  await atomic(root, ".workbench/notes.json", notes);
  return { changeId, note: after };
}
function expectNote(actual: Note | null, expected: unknown): void {
  if (digest(actual) !== digest(expected))
    throw new ArtworkError("WB_CONFLICT", "This note changed elsewhere; reload before changing it");
}
export async function updateNote(root: string, id: string, request: { expectedNote: Note; body: string; shape: NoteShape }) {
  return withLock(root, "edit", async () => {
    validId(id);
    object(request, ["expectedNote", "body", "shape"]);
    validateNote(request.body, request.shape);
    const notes = await listNotes(root, false), index = notes.findIndex(n => n.id === id);
    if (index < 0) throw new ArtworkError("WB_NOT_FOUND", "Unknown note");
    const before = notes[index];
    expectNote(before, request.expectedNote);
    if (digest({ body: before.body, shape: before.shape }) === digest({ body: request.body, shape: request.shape }))
      return { changeId: null, note: before };
    const after: Note = { ...before, body: request.body, shape: request.shape, updatedAt: new Date().toISOString() };
    delete after.handled;
    return writeChange(root, notes, before, after, index);
  });
}
export async function deleteNote(root: string, id: string, request: { expectedNote: Note }) {
  return withLock(root, "edit", async () => {
    validId(id);
    object(request, ["expectedNote"]);
    const notes = await listNotes(root, false), index = notes.findIndex(n => n.id === id);
    if (index < 0) throw new ArtworkError("WB_NOT_FOUND", "Unknown note");
    expectNote(notes[index], request.expectedNote);
    return writeChange(root, notes, notes[index], null, index);
  });
}
export async function reverseNoteChange(root: string, changeId: string) {
  return withLock(root, "edit", async () => {
    const change = await json<NoteChange | null>(root, `.workbench/note-history/${validId(changeId)}.json`, null);
    if (!change) throw new ArtworkError("WB_NOT_FOUND", "Unknown note change");
    const id = (change.after ?? change.before)!.id, notes = await listNotes(root, false);
    const current = notes.find(n => n.id === id) ?? null;
    expectNote(current, change.after);
    return writeChange(root, notes, current, change.before, change.index);
  });
}
export async function saveNote(
  root: string,
  request: {
    expectedRevision: string;
    body: string;
    shape: NoteShape;
    objectId?: string;
  },
  host: HostOptions,
): Promise<Note> {
  return withLock(root, "edit", async () => {
    object(
      request,
      ["expectedRevision", "body", "shape", "objectId"],
      ["expectedRevision", "body", "shape"],
    );
    const s = request.shape;
    validateNote(request.body, s);
    if (request.objectId !== undefined) validId(request.objectId);
    const view = await captureReview(root, request.expectedRevision, host),
      note: Note = {
        id: randomUUID(),
        viewId: view.id,
        baseId: view.baseId,
        body: request.body,
        shape: s,
        imageSize: { width: view.image.width!, height: view.image.height! },
        createdAt: new Date().toISOString(),
        ...(request.objectId ? { objectId: request.objectId } : {}),
      };
    const notes = await json<Note[]>(root, ".workbench/notes.json", []);
    await writeChange(root, notes, null, note, notes.length, `create-${note.id}`);
    return note;
  });
}
export async function listNotes(
  root: string,
  pendingOnly: boolean,
): Promise<Note[]> {
  const notes = await json<Note[]>(root, ".workbench/notes.json", []);
  return pendingOnly ? notes.filter((n) => !n.handled) : notes;
}
export async function markHandled(
  root: string,
  ids: string[],
  versionId: string,
): Promise<void> {
  return withLock(root, "edit", async () => {
    const versions = await json<Version[]>(
      root,
      ".workbench/version-index.json",
      [],
    );
    if (!versions.some((v) => v.id === versionId && v.kind === "rendered"))
      invalid("Handling requires a real rendered version");
    const notes = await listNotes(root, false);
    for (const id of ids) {
      validId(id);
      const note = notes.find((n) => n.id === id);
      if (!note) invalid("Unknown note");
      note.handled = { versionId, at: new Date().toISOString() };
    }
    await atomic(root, ".workbench/notes.json", notes);
  });
}
