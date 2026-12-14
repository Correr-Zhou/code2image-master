export declare class ApiError extends Error {
    code: string;
    status: number;
    constructor(code: string, status: number, message: string);
}
export declare class WorkbenchAPI {
    private token;
    private blobs;
    constructor();
    private acceptTokenFragment;
    private failure;
    request<T>(route: string, method?: string, value?: unknown): Promise<T>;
    state<T>(etag?: string): Promise<{
        value?: T;
        etag: string;
    }>;
    blob(route: string): Promise<Blob>;
    asset(id: string): Promise<string>;
    download(id: string, name: string): Promise<void>;
}
