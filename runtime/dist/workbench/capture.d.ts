import type { WorkbenchManifest, HostOptions, ViewState } from "./model.js";
import { type BaseRecord } from "./state.js";
export interface DrawingCapture {
    id: string;
    sourceRoot: string;
    originalRoot: string;
    files: Record<string, string>;
    drawingHash: string;
}
export declare function captureDrawing(root: string, m: WorkbenchManifest): Promise<DrawingCapture>;
export declare function completeBase(root: string, m: WorkbenchManifest, c: DrawingCapture, host: HostOptions, signal?: AbortSignal): Promise<BaseRecord>;
export declare function initializeBase(root: string, host: HostOptions): Promise<ViewState>;
/** Refresh declared independent assets without rerunning the generator or mutating an old base. */
export declare function refreshAssetBase(root: string, m: WorkbenchManifest, base: BaseRecord): Promise<BaseRecord>;
