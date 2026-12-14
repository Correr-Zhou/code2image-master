import type { RunOptions, RunResult } from './contract.js';
import type { BackendRegistry } from './adapters/registry.js';
/** Validate the whole graph and selected environment before executing any code. */
export declare function renderProject(root: string, registry: BackendRegistry, options: RunOptions): Promise<RunResult>;
