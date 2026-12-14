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
export function drawLayerHighlight(app: HighlightContext, svg: SVGSVGElement): void {
  const layer = !app.reviewId && !app.compareIds && app.tab !== "compare"
    ? app.selected : undefined;
  const focused = layer && layer.visible !== false && layer.id !== "base" ? layer : undefined;
  const previous = app.sceneNode.dataset.focusLayer;
  app.sceneNode.dataset.focusLayer = focused?.id ?? "";
  app.sceneNode.classList.toggle("has-layer-focus", !!focused);
  for (const node of app.sceneNode.querySelectorAll<HTMLElement>("[data-layer-id]"))
    node.classList.toggle("is-focused-layer", node.dataset.layerId === focused?.id);
  if (focused?.kind !== "image") return;

  const source = app.sceneNode.querySelector<HTMLImageElement>(
    `img[data-layer-id="${CSS.escape(focused.id)}"]`,
  );
  if (!source?.src) return;
  const ns = "http://www.w3.org/2000/svg";
  const append = (parent: Element, tag: string, attributes: Record<string, string | number>) => {
    const node = document.createElementNS(ns, tag);
    for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, String(value));
    parent.append(node);
    return node;
  };
  const unit = 1 / app.zoom;
  const defs = append(svg, "defs", {});
  const filter = append(defs, "filter", {
    id: "active-layer-halo", filterUnits: "userSpaceOnUse", "color-interpolation-filters": "sRGB",
    x: focused.x - 8 * unit, y: focused.y - 8 * unit,
    width: focused.width + 16 * unit, height: focused.height + 16 * unit,
  });
  // A crisp silhouette stays legible on detailed art; a wider halo softens it.
  append(filter, "feMorphology", { in: "SourceAlpha", operator: "dilate", radius: 1.05 * unit, result: "expanded" });
  append(filter, "feComposite", { in: "expanded", in2: "SourceAlpha", operator: "out", result: "edge" });
  append(filter, "feGaussianBlur", { in: "expanded", stdDeviation: 3 * unit, result: "halo" });
  append(filter, "feFlood", { class: "layer-highlight-color", "flood-opacity": .38, result: "glowColor" });
  append(filter, "feComposite", { in: "glowColor", in2: "halo", operator: "in", result: "softHalo" });
  append(filter, "feMorphology", { in: "SourceAlpha", operator: "dilate", radius: 2 * unit, result: "outer" });
  append(filter, "feComposite", { in: "outer", in2: "expanded", operator: "out", result: "rim" });
  append(filter, "feFlood", { "flood-color": "#ffffff", "flood-opacity": .65, result: "rimColor" });
  append(filter, "feComposite", { in: "rimColor", in2: "rim", operator: "in", result: "lightRim" });
  append(filter, "feFlood", { class: "layer-highlight-color", "flood-opacity": .94, result: "edgeColor" });
  append(filter, "feComposite", { in: "edgeColor", in2: "edge", operator: "in", result: "blueEdge" });
  append(filter, "feFlood", { class: "layer-highlight-color", "flood-opacity": .035, result: "tint" });
  append(filter, "feComposite", { in: "tint", in2: "SourceAlpha", operator: "in", result: "contentTint" });
  const merge = append(filter, "feMerge", {});
  for (const input of ["softHalo", "lightRim", "contentTint", "blueEdge"])
    append(merge, "feMergeNode", { in: input });
  append(svg, "image", {
    href: source.src, x: focused.x, y: focused.y,
    width: focused.width, height: focused.height, preserveAspectRatio: "none",
    filter: "url(#active-layer-halo)", "data-highlight-layer": focused.id,
    class: "layer-content-highlight" + (previous !== focused.id ? " is-entering" : ""),
    "pointer-events": "none", "aria-hidden": "true",
  });
}
