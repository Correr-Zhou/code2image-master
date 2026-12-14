import { atomic, json, validId } from "./io.js";
import { readState } from "./state.js";

export interface JobRecord {
  id: string;
  status: "queued" | "running" | "succeeded" | "failed" | "cancelled";
  versionId?: string;
  error?: { code: string; message: string };
  expectedRevision: string;
  startedAt: string;
  ownerPid: number;
}
export function publicJob(job: JobRecord) {
  return { id: job.id, status: job.status, ...(job.versionId ? { versionId: job.versionId } : {}), ...(job.error ? { error: job.error } : {}) };
}
export async function saveJob(root: string, job: JobRecord): Promise<void> {
  await atomic(root, `.workbench/jobs/${validId(job.id)}.json`, { ...publicJob(job), expectedRevision: job.expectedRevision, startedAt: job.startedAt, ownerPid: job.ownerPid });
}
/** Completed work stays queryable when its original server is no longer present. */
export async function recoverJob(root: string, id: string): Promise<JobRecord | null> {
  const record = await json<JobRecord | null>(root, `.workbench/jobs/${validId(id)}.json`, null);
  if (!record || record.id !== id) return null;
  if (record.status !== "queued" && record.status !== "running") return record;
  // Read another live preview's checkpoint without completing its job early.
  if (Number.isInteger(record.ownerPid) && record.ownerPid > 0) {
    try { process.kill(record.ownerPid, 0); return record; }
    catch (e) { if ((e as NodeJS.ErrnoException).code === "EPERM") return record; }
  }
  const state = await readState(root);
  const version = state.versions.find(v => v.kind === "rendered" && (v.id === record.versionId || (v.editRevision === record.expectedRevision && v.createdAt >= record.startedAt)));
  if (version) {
    record.status = "succeeded";
    record.versionId = version.id;
  } else {
    record.status = "failed";
    record.error = { code: "WB_JOB_INTERRUPTED", message: "The preview service stopped before this update completed. Your edits are saved; click Update again." };
  }
  await saveJob(root, record);
  return record;
}
