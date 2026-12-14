export declare function relativePath(value: string): string;
/** Disk paths are literal POSIX paths. URL decoding belongs to the HTTP boundary. */
export declare function resolveInside(root: string, relative: string, mustExist: boolean): Promise<string>;
