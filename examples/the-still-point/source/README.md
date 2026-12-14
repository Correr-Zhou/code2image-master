# The Still Point

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

Open `still-point.svg` in a vector editor to edit individual closed Bézier paths. The two ink groups are named `ultramarine` and `vermilion`. Each path ID identifies its bank, row and broad band or companion line. The cream paper is a separate rectangle. The title lives in SVG metadata.

## Render

Copy this folder to a fresh directory. Use Node.js 22 (tested with 22.22.3). The package lock pins the SVG rasterizer, its platform binaries, and the PNG encoder. No fonts or other assets are needed.

```sh
npm ci
node render.cjs final.png
```

The renderer draws from `parameters.json` and `draw.cjs`, samples the geometry at three times publication resolution, and writes a 2560 × 1440 RGB PNG.

## Edit

Coordinates and widths use the SVG's 1280 × 720 viewBox. Change `center` to move the opening, or `apertureRadii` to change its horizontal and vertical scale. The inverse of the two-dimensional potential map turns straight rows into the upper and lower banks. `shear` staggers their crests. `rise` and `riseLength` control the height and run of the climb.

`pitch` is the period of the field. Within one period, `broadWidth` controls the main band, and `hairlineOffset` and `hairlineWidth` position and size its thin companion. Keep both stripes and their separating spaces inside the period. `accentFirst` and `accentCount` place the red group by counting rows outward from the upper rim, starting at zero. The three hex colors are editable.

After a parameter change, regenerate the SVG with `node draw.cjs > still-point.svg`. To render a hand-edited SVG, run `node render.cjs final.png still-point.svg`.
