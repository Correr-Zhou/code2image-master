# Sound in Space

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The master drawing uses a 1600 × 900 design grid and exports at 2560 × 1440. `poster.svg` contains the complete editable vector poster. Its groups hold the paper, original headline outlines, outward fronts, reflected fronts, wall, and exhibition information. The two footer entries are live text set in the bundled Liberation Sans Bold 2.1.5. Install that font to edit the SVG in a desktop vector editor. The PNG renderer loads it directly.

## Render

Use Node.js 22.22.3 and the exact npm dependency in `package.json`. From this directory run the following commands. In the supplied workspace the dependency is already available.

```sh
npm install
node render.cjs --output ../final.png
```

## Edit

Change the colors, copy, cap heights, positions, wave radii and band widths in `parameters.json`. Each outgoing front's position is a fraction of the distance from the source to the wall. The return uses offsets left and down from that same point. Both families share the wall's reflection height. The headline's compact alphabet and its pair spacing are in `letters.cjs`. Each outline is drawn on a 100-unit cap-height grid. Add a glyph there to use a new headline character.

Regenerate the SVG and PNG together after changing the parameters or drawing code.

```sh
node render.cjs --write-svg poster.svg --output ../final.png
```

To export edits made directly to the vectors in `poster.svg`, run the SVG through the renderer.

```sh
node render.cjs --from-svg poster.svg --output ../final.png
```

`draw.cjs` builds all geometry from the parameters. `render.cjs` uses @resvg/resvg-js 2.6.2. The headline outlines were drawn for this poster. The artwork page links to the footer font. Its complete license is under `assets/`.
