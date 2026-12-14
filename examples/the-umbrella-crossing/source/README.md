# The Umbrella Crossing

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

An original four-ink screen print on a warm paper ground. The output is a 2560 × 1440 indexed PNG. Every pixel selects one of the four inks or the paper color.

## Reproduce the print

Use Python 3.12 and Node.js 22 with npm. The verified runtime versions are Python 3.12.3 and Node.js 22.22.3. Python uses only the standard library. Install the locked rendering dependency and run the drawing from this folder.

```sh
npm ci --no-audit --no-fund
python3 -B render.py final.png
```

## Edit the artwork

Open `crossing.svg` in a vector editor to change individual contours, patterns or groups. The SVG contains its own shapes and requires no linked assets or fonts. To rasterize hand-edited paths with the five-color palette, run `node raster.cjs crossing.svg final.png`.

For parametric changes, edit `parameters.json`. It contains the four inks and paper, the wet street's stripe width, pitch, and length in metres, rain density, deterministic print seed, the orthographic camera, and each walker's placement, direction, stride, height, canopy spread, panel count, tilt and fabric. The child and adult are individually named. Moving or resizing their umbrellas affects how much of the smaller canopy is concealed.

Regenerate both files with `python3 -B render.py final.png --svg crossing.svg`. This replaces manual edits to the SVG with a fresh rendering of the code and parameter values.

`model.py` holds the camera, shared world geometry, fabric surface and limb solver. `figure.py`, `umbrellas.py` and `street.py` draw the native paths. `painting.py` composes the scene in depth order. The final raster pass maps antialiased boundary samples to the nearest ink or paper color.
