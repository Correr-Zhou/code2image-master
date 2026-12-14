import type { Check, NodeSpec, ResolvedArtifact, WorkerResponse } from './contract.js';
/** Inspect bytes, never infer file format or semantic content from a filename. */
export declare function inspectArtifacts(node: NodeSpec, outputDir: string, response: WorkerResponse): Promise<{
    artifacts: Record<string, ResolvedArtifact>;
    checks: Check[];
}>;
