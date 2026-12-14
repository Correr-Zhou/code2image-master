import type { LoadedProject } from './contract.js';
/** Stable JSON preserves prototype-like keys as own properties. */
export declare function normalizedJson(value: unknown): string;
/** The portable source boundary excludes any machine link appended after capture. */
export declare function declaredProjectFiles(project: LoadedProject): string[];
/** Hash the actual captured bytes, including the saved manifest and parameters. */
export declare function sourceDigest(project: LoadedProject): Promise<string>;
/** Machine dependency links are excluded; declared source/input bytes must stay captured. */
export declare function assertSourceIntegrity(project: LoadedProject, expected: string): Promise<void>;
/** Copies only declared project data. Prepared machine dependencies stay external. */
export declare function snapshotProject(project: LoadedProject, runDir: string): Promise<{
    project: LoadedProject;
    sourceDigest: string;
}>;
