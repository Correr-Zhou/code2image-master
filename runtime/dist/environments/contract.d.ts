import type { HostConfig, JsonObject } from '../contract.js';
export interface EnvironmentProfile {
    technologies: string[];
    runtime?: 'node' | 'python' | 'browser';
    npm?: {
        packageJson: string;
        lockFile: string;
    };
    python?: {
        requirements: string;
    };
}
export interface EnvironmentFileV1 {
    schemaVersion: 1;
    profiles: Record<string, EnvironmentProfile>;
    nodes: Record<string, string>;
}
export interface NodeEnvironmentBinding {
    host: HostConfig;
    dependencyRoot: string;
    evidence: JsonObject;
    hasThirdPartyDependencies: boolean;
}
export interface PreparationOptions {
    host: HostConfig;
    targets?: string[];
    cacheRoot?: string;
    basePython?: string;
    checkOnly?: boolean;
    isolated?: boolean;
    allowLarge?: string[];
    signal?: AbortSignal;
}
export interface EnvironmentReceipt {
    schemaVersion: 1;
    id: string;
    profileId: string;
    status: 'ready' | 'missing' | 'failed' | 'needs-confirmation';
    source: 'existing' | 'cache' | 'installed' | 'unprepared';
    elapsedMs: number;
    evidence: JsonObject;
    logPath?: string;
    error?: {
        code: string;
        message: string;
    };
}
export interface PreparationResult {
    scope: 'declared-requirements';
    status: 'ready' | 'missing' | 'failed' | 'needs-confirmation';
    bindings: Record<string, NodeEnvironmentBinding>;
    receipts: EnvironmentReceipt[];
    elapsedMs: number;
    actions: JsonObject[];
}
