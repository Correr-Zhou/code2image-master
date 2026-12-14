# Slack Reach

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

A wordless field drawing of two opposing ocean currents and the pocket of quiet water between them. The native image is 2560 × 1440 pixels.

## Reproduce the PNG

Use Node.js 18 or newer and npm. The publication render used Node.js 24.16.0 and the pinned SVG rasterizer `@resvg/resvg-js@2.6.2`. npm installs the matching Resvg native binding for the host platform. No other artwork, fonts or assets are needed.

From this directory, run

```sh
npm install --include=optional --no-audit --no-fund
node render.cjs final.png
```

To write both an editable SVG and a PNG after changing the source, run

```sh
node render.cjs final.png --svg artwork.svg
```

The generated `artwork.svg` contains the complete native paths grouped by current, then by exterior traces, principal filaments, seams and suspended silt. To rasterize hand edits to the SVG, open it in a vector editor and export at its intrinsic dimensions. Running the generator with `--svg artwork.svg` replaces those hand edits with the procedural version.

## Edit the field

The picture uses the outside branch of the analytic potential-plane map `w = z + a²/z`. A seed's signed flux is the imaginary component of `w`. Sweeping its potential at constant flux gives the continuous trajectory exactly. A smooth planar warp opens the side basins, bends the two short throats and carries every neighbouring trajectory with it. The two signed flux families travel in opposing directions and leave the water at the center unseeded. This mathematical construction is an artistic flow field.

- `field.json` contains the core radius, mouth spread and width for each current, the shared tilt and shear, the palette, ink strength, suspended-mark contrast and curve sampling step.
- `field.cjs` evaluates exact streamline positions and the corresponding velocity in the drawn plane. A smaller `samplingStep` increases the number of samples along each curve.
- `seeds.json` retains the actual signed flux, start and end potentials, relative width and pigment parameters of each mark. Run `node plant.cjs` to create an editable copy. Edit it to move, shorten, delete or add individual traces. When the file is present the renderer uses it. Otherwise it builds the same default seed table in memory.
- `plant.cjs` rebuilds the seed table deterministically. Run `node plant.cjs` after changing the planting seed, number of families, starting flux or interval in `field.json`. This overwrites manual changes to `seeds.json`.
- `marks.cjs` shapes tapered filaments, while `render.cjs` selects pigment, assembles the grouped SVG curves and exports the PNG. Lengths and widths in the field use an internal drawing width of 1000 units.
