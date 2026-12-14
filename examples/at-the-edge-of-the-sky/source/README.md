# At the Edge of the Sky

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The poster is drawn in SVG with original path lettering. The generated `poster.svg` is a self-contained vector master. Its named groups include the celestial chart, ringed world, public hall, headline and event details.

## Render

Use Node.js 22.22.3 and npm. From a copy of this directory, run

```sh
npm ci
node render.cjs final.png
```

The output is a 2560 × 1440 PNG. To export a fresh vector master along with the PNG, run

```sh
node render.cjs final.png poster.svg
```

The only nonstandard runtime dependency is `@resvg/resvg-js` 2.6.2. The lockfile pins its platform bindings. The included glyph paths supply all lettering.

## Edit

- Edit `parameters.json` to change the ink colors, fan geometry, arc divisions, planet location, size and tilt, or inscription text and spacing. Layout lengths use a 1280 × 720 coordinate system. The SVG scales them by two for publication.
- The upper arc uses a middle height, an edge height and a division count. The fan origin sits on the entrance axis at x = 640. The ringed planet scales around its own center.
- `sky.cjs` constructs the night sky. `elevation.cjs` draws the public entrance and mirrored wings. `render.cjs` builds the title frieze and assembles the page.
- `letters.cjs` contains the display outlines, inscription strokes, advances and text layout. The supporting alphabet covers A–Z, the digits 1 and 2, spaces and the raised dot. The display outlines cover the original title. Additional glyphs can be drawn on its 100-unit cap-height grid.
- Edit paths in `poster.svg` directly for individual contour changes. Regenerating the SVG from code replaces that file.
