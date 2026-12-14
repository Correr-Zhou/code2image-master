export interface TechnologyEntry {
    schemaVersion: 1;
    id: string;
    name: string;
    aliases: string[];
    kind: 'language' | 'library' | 'runtime' | 'format' | 'application';
    summary: string;
    tags: string[];
    backends: string[];
    inputs: string[];
    outputs: string[];
    editable: string[];
    preparation: 'builtin' | 'npm' | 'python' | 'existing-program' | 'custom';
    status: 'candidate' | 'documented' | 'example' | 'verified';
    limitations: string[];
    sources: string[];
    reference?: string;
    evidence: {
        path: string;
        scope: string;
    }[];
}
export interface CatalogHit {
    id: string;
    name: string;
    summary: string;
    status: TechnologyEntry['status'];
    preparation: TechnologyEntry['preparation'];
    reasons: string[];
}
/** Reads data only; references, evidence and neighboring executable files are never imported or read. */
export declare function loadCatalog(extraDirectories?: string[]): Promise<TechnologyEntry[]>;
/** Deterministic metadata matching; short hits deliberately omit references and execution evidence. */
export declare function searchCatalog(entries: TechnologyEntry[], query: string, limit?: number): CatalogHit[];
