export type StyleStatus = 'suggested' | 'documented' | 'example' | 'verified';
export interface StyleEvidence {
    path: string;
    scope: string;
}
export interface StyleRoute {
    id: string;
    tools: {
        id: string;
        role: 'primary' | 'support';
        purpose: string;
    }[];
    status: StyleStatus;
    evidence: StyleEvidence[];
    limitations: string[];
}
export interface StyleEntry {
    schemaVersion: 1;
    id: string;
    name: string;
    aliases: string[];
    summary: string;
    tags: Record<string, string[]>;
    status: StyleStatus;
    references: {
        card?: string;
        techniques?: string;
        components: string[];
    };
    routes: StyleRoute[];
    evidence: StyleEvidence[];
    limitations: string[];
}
export interface StyleHit {
    id: string;
    name: string;
    summary: string;
    status: StyleStatus;
    reasons: string[];
    routes: {
        id: string;
        status: StyleStatus;
        tools: {
            id: string;
            role: 'primary' | 'support';
        }[];
    }[];
}
export interface StyleSearchOptions {
    tool?: string;
    limit?: number;
}
/** Reads JSON metadata only; referenced documents, images and executable components remain unopened. */
export declare function loadStyleCatalog(root?: string): Promise<StyleEntry[]>;
/** Matching is deterministic and independent of a renderer, environment or component import. */
export declare function searchStyles(entries: StyleEntry[], query: string, options?: StyleSearchOptions): StyleHit[];
