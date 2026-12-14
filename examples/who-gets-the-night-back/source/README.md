# The night shift.

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

This original Bellwether exhibition poster is drawn in SVG. The complete editable artwork is `poster.svg`. For direct editing, install the three Liberation font files listed on the artwork page so text retains its intended metrics.

## Rerun

Use Node.js 18 or later with npm and a platform supported by `@resvg/resvg-js` 2.6.2. From this directory run:

```sh
npm ci
node render.cjs rendered.png rebuilt.svg
```

The first output is exactly 2560 × 1440 pixels. The optional second output contains the same vector geometry and editable text. The renderer loads only the bundled font files. It reads all source files relative to the script and writes output paths relative to the current working directory.

## Edit

Change the town name, title lines, introductory text, three neighborhood names and counts, symbol value or palette in `parameters.json`. District totals and converted counts must be exact multiples of the per-symbol quantity. The two halves share an automatically spaced row scale. Adjust the native streetlight geometry and engraved night landscape in `drawing.cjs`; change the page grid, legend or caption in `render.cjs`. The two symbol definitions in the SVG are reused for every countable lamp. The legend is outside the three district groups.

Liberation fonts 2.1.5 are distributed under the SIL Open Font License. See `fonts/LICENSE.txt`. Exact rasterizer dependencies are pinned in `package.json` and `package-lock.json`.
