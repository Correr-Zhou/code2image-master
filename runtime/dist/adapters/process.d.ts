import type { AdapterContext, EnvironmentInfo, HostConfig, LoadedProject, WorkerResponse } from '../contract.js';
export declare function responseProtocol(raw: unknown, nodeId: string): WorkerResponse;
export declare function runWorker(executable: string, args: string[], context: AdapterContext): Promise<WorkerResponse>;
/** Evidence is emitted by the selected interpreter; executable overrides never fall back. */
export declare function probeEnvironment(backend: string, adapterVersion: string, executable: string, args: string[], host: HostConfig, project: LoadedProject): Promise<EnvironmentInfo>;
export declare function entryPath(context: AdapterContext): Promise<string>;
