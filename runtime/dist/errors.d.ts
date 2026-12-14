export declare class ArtworkError extends Error {
    readonly code: string;
    readonly nodeId?: string | undefined;
    constructor(code: string, message: string, nodeId?: string | undefined);
}
