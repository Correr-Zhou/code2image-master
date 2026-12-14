export interface CommandOptions {
    executable: string;
    args: string[];
    cwd: string;
    logPath?: string;
    env?: NodeJS.ProcessEnv;
    timeoutMs: number;
    signal?: AbortSignal;
    maxCaptureBytes?: number;
}
export declare function runCommand(options: CommandOptions): Promise<{
    stdout: string;
    elapsedMs: number;
}>;
