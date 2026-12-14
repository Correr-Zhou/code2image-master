# The Hares Between the Rows

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The editable drawing is `hares.svg`. Its warm ground is a rectangle. The teal sheet is a single compound path with one outer contour and 904 closed cutouts. The title is stored in SVG metadata. The canvas is 2560 × 1440 pixels.

## Render the PNG

In a fresh copy of this directory, use Node.js 22 and run

```sh
npm ci
node render.cjs rendered.png
```

The renderer uses the native paths in `hares.svg`. It preserves narrow joins when sampling the cut edges at the publication size. All assets are included.

## Edit the drawing

Edit the SVG contour nodes directly, or regenerate the SVG from the original drawing code with Python 3.12. The Python dependencies are pinned in `requirements.txt`.

```sh
python -m pip install -r requirements.txt
python build.py
node render.cjs rendered.png
```

`build.py` replaces `hares.svg` with geometry from the Python drawing files. Save direct SVG edits under another name before rebuilding.

- `parameters.json` controls the two hex colors, the planting seed and stalk width. The original seed is 73 and stem width is a multiplier with a default of 1.0.
- `hares.py` holds the two profile outlines, eye tabs and principal cutouts. `markings.py` holds the smaller coat incisions.
- `field.py` places the hares from the selected field camera and draws the banks, stalks and grain. `marks_field.py` defines the furrow cuts and fallen culms.
- `geometry.py` contains the native curve and projection operations. `build.py` unites the paper, removes the cutouts and discards loose offcuts.
