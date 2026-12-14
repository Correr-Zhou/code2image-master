import type { HostConfig } from '../contract.js';
import type { PreparationResult } from './contract.js';
/** CLI interrupts cancel owned work; callers await cleanup before removing handlers. */
export declare function cliCancellation(): {
    signal: AbortSignal;
    dispose: () => void;
};
/** Resolve explicit native selections without turning defaults into overrides. */
export declare function preparationHost(root: string, host: HostConfig): HostConfig;
/** Routine summaries omit dependency inventories and local per-node binding maps. */
export declare function preparationSummary(result: PreparationResult, standalone?: boolean): Record<string, unknown>;
export declare function environmentMain(command: 'doctor' | 'prepare', argv: string[]): Promise<number>;
