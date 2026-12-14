# The Dandelion Takes Off

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

Open artwork.svg in a vector editor to edit the native paths. Its groups separate the ghost, face, grip, bent stem, seed clock, loose seeds and meadow.

## Rebuild

From this directory, run the commands below. The verified environment uses Python 3.12.13, Node.js 24.16.0 and npm 11.13.0. Python uses only its standard library. The lockfile pins the resvg native renderer to version 2.6.2.

```sh
npm ci
node render.cjs output.png
```

The replay regenerates artwork.svg and exports a 2560 × 1440 PNG. Save hand-edited SVG variants under their own names before regenerating.

## Editable controls

parameters.json sets the camera azimuth, elevation, zoom and projected origin, stem bending load, clock radius and seed density, sun direction and main colors. In paint.py the grip anchors both hand and stem, and the stem terminates at the clock hub. dandelion.py sorts the seed tufts by depth around the hub. Wide camera changes can require a corresponding redraw of the near hand.
