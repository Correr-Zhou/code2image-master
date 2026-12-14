import type { WorkbenchManifest, EditDoc, Box, Binding, Scalar } from "./model.js";
export declare function invalid(message: string): never;
export declare function object(value: unknown, fields: string[], required?: string[]): Record<string, unknown>;
export declare function text(value: unknown, max?: number): asserts value is string;
export declare function box(value: Box, canvas: WorkbenchManifest["canvas"]): void;
export declare function pointerParts(pointer: string): string[];
export declare function pointerTarget(value: unknown, pointer: string): {
    parent: Record<string, unknown>;
    key: string;
};
export declare function bindingValue(binding: Binding, value: unknown): asserts value is Scalar;
export declare function loadManifest(root: string): Promise<WorkbenchManifest>;
export declare function validateEdits(value: unknown, m: WorkbenchManifest): asserts value is EditDoc;
