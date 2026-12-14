import type { Locale, HostOptions } from "./model.js";
export interface ServerHandle {
    origin: string;
    token: string;
    artworkId: string;
    close(): Promise<void>;
}
export declare function startServer(root: string, options?: {
    port?: number;
    locale?: Locale;
    host?: HostOptions;
    onClose?: () => void;
}): Promise<ServerHandle>;
