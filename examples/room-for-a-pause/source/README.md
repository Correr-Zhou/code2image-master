# ROOM FOR A PAUSE

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

## Render

With Node.js 22 and npm, run these commands in this directory.

```sh
npm ci
node render.cjs rendered.png
```

The output is a 2560 × 1440 PNG. The drawing uses the native SVG paths and original capitals in this package. The version lock includes the platform-specific Resvg rasterizer.

To write a new vector copy along with the PNG, run `node render.cjs rendered.png edited.svg`. The generated `artwork.svg` can also be edited directly in a vector editor.

## Adjust the drawing

`parameters.json` sets the paper and ink colors, the position and scale of the blue uprights, and the width of the opening between them. Positions and lengths on the page use a 1280 × 720 viewBox. Two output pixels equal one page unit.

- `mark.opening` measures the clear width at the top of the sign in its local coordinates. The right-hand path moves with it.
- `title.interval` measures from the right edge of the sign to the first capital's stem. `topFromMark` places the cap line below the top of the sign.
- `capHeight` sets letter size in page units. Tracking, word space and stroke width use the lettering's ten-unit cap-height grid.

`profile.cjs` contains the two Bézier contours. `lettering.cjs` holds the original glyph paths and optical pair adjustments for the supplied phrase. `render.cjs` composes them into the editable vector and rasterizes it. No external font files are needed.
