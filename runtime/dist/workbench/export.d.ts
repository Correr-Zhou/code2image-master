import type { ExportReceipt } from "./model.js";
export declare function exportVersion(root: string, versionId: string, destination: string, format: "png" | "source"): Promise<ExportReceipt>;
