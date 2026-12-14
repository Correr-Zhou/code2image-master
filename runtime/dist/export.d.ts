import type { LoadedProject, RunResult } from './contract.js';
/** Latest's artifact checks alone cannot attest that captured source stayed intact. */
export declare function successfulSnapshot(root: string, runId?: string): Promise<{
    result: RunResult;
    project: LoadedProject;
}>;
export declare function exportBundle(root: string, destination: string, options?: {
    runId?: string;
}): Promise<{
    destination: string;
    files: string[];
    runId: string;
}>;
