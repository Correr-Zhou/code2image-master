# Breath Between Bells

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The poster is a 2560 × 1440 drawing in one ultramarine ink on warm ivory. Each letter has an original Bézier outline. The SVG is self-contained and requires no fonts.

## Render

Use Node.js and npm. The verified runtime is Node.js 22.22.3. The lockfile pins resvg 2.6.2 and its platform bindings. Run these commands in this directory.

```sh
npm ci
node render.cjs ../final.png
```

## Edit

Open `poster.svg` in a vector editor to edit individual nodes. All eighteen letters have separate named paths, organized by word. To rasterize a manually edited copy, run `node render.cjs ../final.png --from-svg edited.svg`.

For numeric edits, change `parameters.json`. The page coordinates are in pixels from the upper left. The two page colors are set by `paper` and `ink`. Each word has a left ink edge `x`, a `baseline` and a total `width`. The values in `cap` give the letters their descending heights. A single cap height sets a level word. The list of `gaps` gives the clearances between adjacent letter boxes. A negative gap allows their boxes to overlap. The optional `widthFactors` adjust the proportions of individual letters within the total width.

The contour masters and nominal widths for the two alphabets are in `lettering.cjs`, drawn on a 100-unit cap height. To regenerate both deliverables after changing the parameters or masters, run `node render.cjs ../final.png poster.svg`.
