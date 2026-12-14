import type { HostConfig, JsonObject } from '../contract.js';
import type { PreparationOptions } from './contract.js';
export interface ProviderValue {
    host: HostConfig;
    dependencyRoot: string;
    evidence: JsonObject;
    hasThirdPartyDependencies: boolean;
}
export interface ProviderPlan {
    id: string;
    evidence: JsonObject;
    explicit: boolean;
    largeAction?: JsonObject;
    existing?: () => Promise<ProviderValue | undefined>;
    probe(entry: string): Promise<ProviderValue>;
    install(entry: string, logPath: string): Promise<void>;
}
export declare function digest(...inputs: (string | Buffer)[]): string;
export declare function environmentIdentity(declarations: Buffer[], evidence: JsonObject, sourceDigest: string): string;
export declare function sourceSettings(kind: 'npm' | 'python', root: string, extra?: string, extraFiles?: (string | undefined)[]): Promise<string>;
export declare function findExecutable(selected: string): Promise<string>;
export declare function commandContext(options: PreparationOptions, cwd: string): {
    cwd: string;
    timeoutMs: number;
    signal: AbortSignal | undefined;
};
export declare function nodeIdentity(options: PreparationOptions, root: string): Promise<{
    executable: string;
    version: string;
    resolvedExecutable: string;
}>;
export declare function pythonIdentity(selected: string, options: PreparationOptions, root: string): Promise<{
    executable: string;
    version: string;
    prefix: string;
    basePrefix: string;
}>;
