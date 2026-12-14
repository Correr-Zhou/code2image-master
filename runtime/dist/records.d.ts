import type { RunResult } from './contract.js';
export declare function writeRecord(result: RunResult): Promise<void>;
/** Atomically amend a persisted run when final publication checks fail. */
export declare function replaceRecord(result: RunResult): Promise<void>;
export declare function readLatest(root: string): Promise<RunResult | null>;
export declare function replacePointer(root: string, runId: string): Promise<void>;
export declare function publishLatest(root: string, result: RunResult): Promise<void>;
/** Read and fully verify an exact historical successful run. */
export declare function readRun(root: string, runId: string): Promise<RunResult>;
