export interface Guidance {
    path: string;
    status: 'available' | 'missing' | 'remote';
    text: string | null;
}
/** Selected references are text only: never import code, execute it, or fetch remote URLs. */
export declare function readGuidance(file?: string): Promise<Guidance | null>;
