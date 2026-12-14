import type { HostOptions, Version } from "./model.js";
export declare function updatePreview(root: string, host: HostOptions, signal?: AbortSignal, expectedRevision?: string): Promise<Version>;
