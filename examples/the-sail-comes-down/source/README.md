# The Sail Comes Down

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

An original, single-ink woodcut. The finished sheet measures 2560 × 1440 pixels. Its PNG stores one bit per pixel and two palette entries, black ink and warm paper.

## Rerun

Copy this directory to a working directory. With Node.js 22 and npm installed, run

```sh
npm ci
node render.cjs final.png
```

To generate both the print and a fresh editable SVG, run

```sh
node render.cjs final.png plate.svg
```

The renderer uses the pinned @resvg/resvg-js 2.6.2 dependency and Node's built-in PNG compression. The original impression was made with Node.js 22.22.3 on Linux x64. No fonts, linked images, browser or network services are used during rendering.

## Edit the print

Open **the-sail-comes-down.svg** in a vector editor to edit the completed paths. Named groups contain the weather, coast, water, deck, rigging, sail, boom, crew, hull, wharf and ink-transfer marks.

**parameters.json** contains the values used to draw the plate.

- **windPressure** controls the deflection of the sail pocket. The sail seams, leech and the gathering hands follow the same surface. The selected value is 1.
- **waterChop** controls the amplitude of the cuts in the surrounding water. The selected value is 1.
- **cutSeed** fixes variations in plank grain, canvas cuts, water, net floats and gaps in the ink.
- **ink** and **paper** are the two six-digit RGB colors. Use a dark ink and a light stock.
- **camera** sets azimuth and elevation in degrees, projected scale, and origin in the 1280 × 720 drawing coordinates. The sky and carved background are composed for the selected view.

**geometry.cjs** contains the projected hull, sail patch, spar, crew dimensions, grasp targets and footholds. **figures.cjs**, **boatwork.cjs** and **surfaces.cjs** draw their visible forms. **plate.cjs** sets the layer order, framing and occlusion. **native.cjs** supplies the vector paths, tapered gouges and two-bone limb solver. **press.cjs** rasterizes the SVG and writes the two-color PNG.

Direct edits to the supplied SVG belong to that file. Rerunning the drawing uses the parameters and JavaScript geometry.
