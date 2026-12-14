import type { Asset } from "./model.js";
export interface AssetLocation {
    asset: Asset;
    file: string;
}
export declare function storeAsset(root: string, bytes: Buffer, mediaType: string): Promise<Asset>;
export declare function assetFile(root: string, id: string): Promise<AssetLocation>;
export declare function importPng(root: string, file: string, width: number, height: number): Promise<Asset>;
