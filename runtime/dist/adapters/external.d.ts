import type { BackendAdapter } from '../contract.js';
/** Constructing a proxy never reads or imports extension code. */
export declare function createExternalAdapter(id: string, moduleFile: string): BackendAdapter;
