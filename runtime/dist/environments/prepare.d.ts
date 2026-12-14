import type { PreparationOptions, PreparationResult } from './contract.js';
export declare function defaultEnvironmentCacheRoot(): string;
export declare function prepareProject(root: string, options: PreparationOptions): Promise<PreparationResult>;
export declare function prepareProfileFile(file: string, profileId: string, options: PreparationOptions): Promise<PreparationResult>;
