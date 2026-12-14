import type { LoadedProject } from './contract.js';
/** Read and validate a complete project without importing or executing its code. */
export declare function loadProject(root: string): Promise<LoadedProject>;
