import type { Layer } from "../model.js";
interface HighlightContext {
    sceneNode: HTMLElement;
    selected: Layer | undefined;
    reviewId: string | null;
    compareIds: unknown;
    tab: string;
    zoom: number;
}
/** Temporary editor emphasis; never stored in layer data or mounted for export. */
export declare function drawLayerHighlight(app: HighlightContext, svg: SVGSVGElement): void;
export {};
