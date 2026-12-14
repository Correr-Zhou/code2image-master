# An Island for Two

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The editable artwork is `island.svg`, a self-contained 2560 × 1440 SVG. Open it in a vector editor to adjust the Bézier contours, flat fills, reflection clips and named groups. The loops and reflected figures reference the same native shapes as their above-water counterparts. The SVG has a metadata title and no visible lettering.

## Render the SVG

From this directory, install the declared renderer and write the PNG.

```sh
npm install
node render.cjs final.png
```

With the dependencies already installed, the replay command is simply `node render.cjs`. The default output is `final.png` in the current directory. An optional second argument after the output selects a different input SVG.

## Edit the drawing parameters

`draw.py` contains the original drawing code, ordered figure parts, ground-plane contours and camera projection. It uses the Python standard library. `parameters.json` supplies the following controls.

- The named colors set the sky reflected in the water, coat panels, fur, stone and wet footway.
- The camera's yaw and elevation are in degrees. Scale is logical pixels per centimetre, and origin is in the 1000 × 562.5 drawing coordinate system. The published camera is 10° yaw and 25° elevation. The freehand water accents were composed for this view.
- `leash_sag_cm` sets the vertical drop at the midpoint of the slack leash relative to the straight hand-to-collar line.
- `water_distortion` scales the horizontal displacement between reflection bands. Zero aligns the bands with the geometric mirror.

After editing the code or JSON, regenerate the SVG and render it.

```sh
python3 draw.py
node render.cjs final.png
```

Regeneration replaces `island.svg`. To keep changes made directly in a vector editor, render that SVG directly with `render.cjs`.

## Dependencies used

Node.js 22.22.3, `@resvg/resvg-js` 2.6.2 and its matching platform binary 2.6.2. The verified Linux x64 glibc build uses `@resvg/resvg-js-linux-x64-gnu` 2.6.2. Python 3.12.3 was used to generate the SVG. The PNG render reads only the included SVG and requires no fonts or linked assets.
