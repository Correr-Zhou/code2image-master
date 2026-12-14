# A Place in the Sun

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

A wordless triptych, drawn in code. The native vector original is `artwork.svg`. Its panels, characters, café fittings and furniture contain editable paths. The PNG adds a fine seeded paper grain.

## Rerun

Use Python 3 and Node.js. The verified versions are CPython 3.12.3 and Node.js 22.22.3. Python uses its standard library. The two npm dependencies are pinned in `package.json`. The renderer uses the matching resvg native binding for the host platform.

From a copy of this directory, run

```sh
npm install
node render.cjs final.png
```

The command rebuilds `artwork.svg` and writes the 2560 × 1440 PNG. To render manual edits to the SVG, use `node render.cjs final.png --svg-only-input`.

## Edit

- `parameters.json` controls the three frames, shared camera, chair positions and tilt, sunlight direction, palette and grain. Frame positions use the 1200 × 675 design grid. World positions are in metres. The two sunlight coefficients give horizontal travel per metre of descent.
- `drawing.py` contains the orthographic camera, bentwood geometry, chair pivot, figure anchors and two-link limb solver.
- `figures.py` draws the profiles, clothes, hands, shoes, walking stick and cup around those anchors.
- `cafe.py` draws the shaded pavement, windows, awning, espresso service, flowers and chair surfaces. It clips the cast shadows to sunlit pavement.
- `compose.py` places the three moments on the page. `render.cjs` rasterizes the result and applies the paper grain.

The drawing uses original geometry throughout, with no external image or font assets.
