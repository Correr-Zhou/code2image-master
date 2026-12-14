import type { Scene, HostOptions, Version, WorkbenchManifest, EditDoc } from "./model.js";
import { type StoredVersion, type BaseRecord } from "./state.js";
export declare function storedVersion(root: string, id: string): Promise<StoredVersion>;
export declare function publishVersion(root: string, kind: Version["kind"], base: BaseRecord, scene: Scene, edits: EditDoc, m: WorkbenchManifest, revision: string, files: Record<string, string>, host: HostOptions, pending: boolean, signal?: AbortSignal): Promise<Version>;
export declare function captureReview(root: string, expectedRevision: string, host: HostOptions): Promise<Version>;
