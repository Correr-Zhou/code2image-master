# The Lotus Leaf Lets Go

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

An original gongbi heavy-color painting on a 2560 × 1440 landscape canvas. Open `painting.svg` in a vector editor to work directly with the paths, gradient washes, clipped deposits, silk texture and translucent membranes.

## Rerun

Use Node.js 22.22.3. The sole package is `@resvg/resvg-js` 2.6.2, which installs its platform-specific renderer at the same version. There are no font, image or network inputs to the painting.

Run these commands in a fresh copy of this directory.

```sh
npm install
node render.cjs ../final.png
```

To generate the native SVG as well, pass a second destination.

```sh
node render.cjs ../final.png ../painting.svg
```

## Edit

- `parameters.json` sets the pigment palette, grain strength, random seed, membrane transparency, camera and bead radius. The contact and refraction update with the bead radius. Camera angles are in degrees. Small adjustments around the supplied values preserve the composition.
- `geometry.cjs` holds the spatial leaf contour, folded shelf, surface relief, dragonfly pose, and light direction. Its modeling landmarks are expressed in the selected study view and stored in world space for projection.
- `leaf.cjs`, `bead.cjs`, `dragonfly.cjs` and `water.cjs` draw the subjects and water. `brush.cjs` constructs the variable-width outlines. `painting.cjs` projects the common contours and clipping boundaries. `render.cjs` assembles the SVG and renders the PNG.
- In the SVG, the main groups include `open-water`, `lotus`, `leaf-venation`, `upturned-margin`, `rain-bead`, `ascending-dragonfly` and `silk-tooth`. Each wing has its own group. Regenerating the SVG draws fresh paths from the code and parameter file.
