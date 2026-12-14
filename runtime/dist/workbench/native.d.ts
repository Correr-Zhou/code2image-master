import type { HostOptions, Renderer } from "./model.js";
export declare function programHost(root: string, renderer: Renderer, host: HostOptions, signal?: AbortSignal): Promise<{
    host: HostOptions;
    dependencyRoot?: string;
}>;
export declare function executable(program: string, host: HostOptions): string;
export declare function runCommand(program: string, args: string[], cwd: string, logPath: string, host: HostOptions, signal?: AbortSignal): Promise<void>;
