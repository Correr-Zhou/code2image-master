export declare const hash: (value: Uint8Array | string) => string;
export declare const digest: (value: unknown) => string;
export declare function validId(id: string): string;
export declare function directory(root: string, relative: string): Promise<string>;
export declare function json<T>(root: string, relative: string, fallback?: T): Promise<T>;
export declare function atomic(root: string, relative: string, value: unknown): Promise<void>;
export declare function lock(root: string, name: string, wait?: boolean): Promise<() => Promise<void>>;
export declare function withLock<T>(root: string, name: string, body: () => Promise<T>, wait?: boolean): Promise<T>;
export declare function subroot(root: string, relative: string): Promise<string>;
