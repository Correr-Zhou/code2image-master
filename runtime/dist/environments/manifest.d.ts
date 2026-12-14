import type { ProjectV1 } from '../contract.js';
import type { EnvironmentFileV1 } from './contract.js';
/** Check declarations only; never install, probe, or import artwork code. */
export declare function validateEnvironmentFile(raw: unknown, project?: ProjectV1): EnvironmentFileV1;
/** All declared profile inputs belong to the portable source boundary. */
export declare function environmentDependencyFiles(environment: EnvironmentFileV1): string[];
