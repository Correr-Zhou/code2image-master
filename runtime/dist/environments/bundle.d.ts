import type { PreparationOptions } from './contract.js';
/** Local execution evidence, intentionally separate from portable EnvironmentFileV1. */
export interface BundleReceiptV1 {
    schemaVersion: 1;
    kind: 'code2image-conda-bundle';
    status: 'ready';
    prefix: string;
    paths: {
        python: string;
        node: string;
        npm: string;
        browser: string;
        dependencyRoot: string;
        runtime?: string;
    };
    versions: {
        python: string;
        node: string;
        npm: string;
        browser: string;
    };
    declarations: Record<string, string>;
    provenance: Record<string, unknown>;
    checks: Record<string, unknown>;
}
/** A hint is a candidate, never an override or a reason to mutate its environment. */
export declare function discoverBundle(kind: 'python' | 'node' | 'browser', root: string, options: PreparationOptions): Promise<BundleReceiptV1 | undefined>;
export declare function bundleEvidence(bundle: BundleReceiptV1): {
    existingEnvironment: string;
    bundlePrefix: string;
    bundleSchemaVersion: number;
};
