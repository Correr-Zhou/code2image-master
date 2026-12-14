import type { AdapterContext, BrowserRequest, JsonObject } from '../contract.js';
export interface BrowserOptions {
    selector: string;
    fonts: {
        css: string;
        text: string;
    }[];
    packageFiles: Record<string, string>;
}
export declare function parseBrowserOptions(context: AdapterContext): BrowserOptions;
export interface ArtworkServer {
    origin: string;
    entryUrl: string;
    request: BrowserRequest;
    packageFiles: JsonObject[];
    close(): Promise<void>;
}
/** A resource is a declared capability, never an arbitrary filesystem URL. */
export declare function serveArtwork(context: AdapterContext): Promise<ArtworkServer>;
