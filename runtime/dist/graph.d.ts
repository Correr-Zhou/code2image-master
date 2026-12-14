import type { JsonObject, NodeSpec, ProjectV1 } from './contract.js';
export declare function validateJsonObject(value: unknown, at: string): JsonObject;
/** Validate every node before selecting an execution dependency closure. */
export declare function validateProject(value: unknown): ProjectV1;
export declare function orderNodes(manifest: ProjectV1, targets?: string[]): NodeSpec[];
