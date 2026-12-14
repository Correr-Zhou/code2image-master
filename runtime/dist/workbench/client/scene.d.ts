import type { Scene } from "../model.js";
/** Artwork DOM shared by interactive viewing and headless PNG composition. */
export declare function mountScene(container: HTMLElement, scene: Scene, assetUrls: Record<string, string>, fontFamilies: Record<string, string>): Map<string, HTMLElement>;
