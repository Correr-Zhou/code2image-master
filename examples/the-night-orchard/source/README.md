# The Night Orchard

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The editable plate is `orchard.svg`. Its named groups contain the original vector contours, display lettering, background separations and exhibition details. Install the DejaVu Sans Regular linked on the artwork page to keep the live small text consistent in an SVG editor. The headline uses original outlined capitals.

## Render

From this directory, with Node.js 22.22.3 and npm, run

```sh
npm ci
node render.cjs rerender.png
```

The native renderer produces a 2560 × 1440 RGB PNG. The optional second path saves a fresh editable SVG as well.

```sh
node render.cjs rerender.png orchard.svg
```

## Edit

- `parameters.json` sets the three title lines, supporting copy, print colors, title and flower scales, stem width, flower load, paper grain and seed. Start near the defaults to preserve clearances. The flower load is the tip deflection in drawing units. The flowering arm, receptacle and blossom share that endpoint.
- `plate.cjs` places the type, sky, frame and botanical groups on a 1280 × 720 drawing grid. `blossom.cjs` controls each tepal's position, width, bends and pigment, the stamen fan and the lobed stigma. `cactus.cjs` draws the two ribbed arms, floral tube, bracts and fruit.
- `lettering.cjs` holds the paths and advances for the capitals used in the title. Add a glyph there to introduce a new display letter. The exhibition line and date use the bundled font.
- `render.cjs` rasterizes the vector plate, then applies the seeded paper tooth to the PNG. Set `paperGrain` to zero for a clean vector impression.

Exact packages are declared in `package.json` and `package-lock.json`. The font provenance and license are retained under `fonts/`.
