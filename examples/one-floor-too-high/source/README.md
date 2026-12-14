# One Floor Too High

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

An original wordless ligne claire illustration. The publication canvas is 2560 × 1440.

## Rerun

The verified environment used Python 3.12.3, Node.js 22.22.3 and `@resvg/resvg-js` 2.6.2. Python uses the standard library. The npm package supplies the matching 2.6.2 native rasterizer for the host platform.

From this directory, install the dependency and render.

```sh
npm install
node render.cjs ../final.png
```

To save a newly generated SVG alongside the PNG, supply its path as the second argument.

```sh
node render.cjs ../final.png ../edited.svg
```

## Edit

Open `one-floor-too-high.svg` in a vector editor to edit the paths directly. Its named groups include both people, the red parcel, both doors, the window, the bicycle and the balustrade.

For a code edit, change `parameters.json` and rerun the command above. The palette controls the plaster, dado, ironwork, oak, door, garments and three faces of the parcel. The camera values are azimuth and elevation in degrees, scale in drawing units per metre, then horizontal and vertical framing targets in metres. Stair dimensions are in metres. The sun ray controls projected shadows.

`characters.py` contains the pose construction and hand-drawn figure contours. `artwork.py` builds the stairwell from the projected scene. `fittings.py` contains the original vector geometry for the doors, window view and bicycle. `drawing.py` and `interior.py` supply the projection, figure placement and SVG primitives. The renderer regenerates the picture from these files on each run.
