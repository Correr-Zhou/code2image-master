import type { Scene, HostOptions, Asset, Compositor } from "./model.js";
export declare function prepareFonts(root: string, scene: Scene, host: HostOptions): Promise<void>;
export declare function composeScene(root: string, scene: Scene, destination: string, host: HostOptions, signal?: AbortSignal, override?: Compositor): Promise<Asset>;
