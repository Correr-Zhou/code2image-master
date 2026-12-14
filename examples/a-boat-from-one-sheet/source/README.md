# The paper boat

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

A 2560 × 1440 folding plate for one rectangular sheet. The drawings, including both pocket openings, the opening hull and its graphic marks, are generated as SVG geometry. There are no external image references or linked raster assets.

## Rerun

With Node.js 18 or newer, run `npm install --omit=dev` in this directory, then `node render.js final.png`. To regenerate the fully editable vector plate too, run `node render.js final.png artwork.svg`. The only package required is the pinned version of @resvg/resvg-js in package.json; it includes the platform rasterizer. Typesetting uses the exact font files listed on the artwork page. The license is in fonts/.

## Edit

- **settings.json** controls the page, paper, reverse, ink, water and movement colors, surface camera as [azimuth, elevation] degrees, paper height/width ratio, figure scale and title. The default ratio is A4; US Letter also leaves enough strip to wrap. Keep the ratio between 1.27 and 1.5 for this layout.
- **plate.js** contains instruction wording, tracked free tips, crease lines, motion arrows, diagram spacing and the lower row that opens into the finished hull.
- **geometry.js** defines the isometric pocket construction and the folded hull with a central ridge. Change the normal, light, paper fills and native line treatments in native.js. See the model comments for coordinate orientation.
- **figures.js** contains plane silhouettes and folding primitives. The original editable paths and type are present in artwork.svg as well.

The scene camera is used for both cavities and for the finished hull. The teaching poses for the first four flat folds intentionally keep the folded edge horizontal at the top. Changing the layout or the viewpoint substantially can require moving small labels and checking facet occlusion.
