import type { WorkbenchManifest, ViewState, PatchCommand, EditDoc, Scene } from "./model.js";
export interface BaseRecord {
    id: string;
    sourceHash: string;
    drawingHash: string;
    image: Scene["assets"][string];
    assets: Scene["assets"];
    files: Record<string, string>;
    runId?: string;
    projectRoot?: string;
    sourceBaseId?: string;
    renderer: WorkbenchManifest["renderer"];
}
export interface StoredVersion {
    version: ViewState["versions"][number];
    scene: Scene;
    edits: EditDoc;
    manifest: WorkbenchManifest;
    files: Record<string, string>;
    compositorFiles: Record<string, string>;
}
export declare function drawingFiles(root: string, m: WorkbenchManifest): Promise<{
    sourceRoot: string;
    files: string[];
}>;
export declare function drawingDigest(root: string, m: WorkbenchManifest): Promise<string>;
export declare function compositionFiles(root: string, m: WorkbenchManifest): Promise<Record<string, string>>;
export declare function currentBase(root: string, supplied?: string | null): Promise<BaseRecord | null>;
export declare function readState(root: string): Promise<ViewState>;
export declare function renameArtwork(root: string, request: {
    expectedTitle: string;
    title: string;
}): Promise<{
    title: string;
}>;
export declare function patchState(root: string, command: PatchCommand): Promise<ViewState>;
