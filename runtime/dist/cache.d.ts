import type { Canvas, EnvironmentInfo, Json, JsonObject, NodeSpec, WorkerResponse } from './contract.js';
/** Contract-validated JSON only; object order is immaterial, array order is not. */
export declare function stableJson(value: Json): string;
export declare function cacheKey(args: {
    node: NodeSpec;
    canvas: Canvas;
    params: JsonObject;
    sourceHashes: Record<string, string>;
    inputHashes: Record<string, string>;
    environment: EnvironmentInfo;
}): string;
/** Cache files are copied into private run files, never hardlinked to mutable outputs. */
export declare function restoreCachedNode(cacheDir: string, key: string, outputDir: string, node: NodeSpec): Promise<WorkerResponse | null>;
/** Publish only a complete private copy, with the manifest and all content hashes. */
export declare function storeCachedNode(cacheDir: string, key: string, outputDir: string, response: WorkerResponse): Promise<void>;
