# The Last Seat on the Branch

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

A wordless geometric picture-book spread, drawn in native SVG paths and rendered at 2560 × 1440. Open `spread.svg` in a vector editor to work directly with the leaves, branch, owl, visitor and print texture. The SVG is self-contained.

## Rerun

Copy this source directory to a fresh folder. In that folder, run the following commands with Node.js and npm. The original render used Node.js 22.22.3 and @resvg/resvg-js 2.6.2 on Linux x64. The lockfile includes the renderer’s platform-specific native packages.

```sh
npm ci
node render.cjs render.png
```

To regenerate both the PNG and the editable SVG after a code or parameter edit, run `node render.cjs render.png spread.svg`.

## Edit the drawing

- `parameters.json` sets the palette, the visitor’s world position and scale, the owl’s position, the loaded branch curve, camera and print grain. Coordinates use a 960 × 540 design space. The 3D scene uses positive Y down and positive Z toward the reader.
- The camera array holds yaw and pitch in degrees, scale, and X/Y framing offsets. The visitor’s center is an XYZ point. `branch.owl` moves the owl along the perch and recomputes the curve beneath it. `load` controls the amount of sag, and `plantedOffset` places the inner claw relative to the owl.
- `scene.cjs` projects the scene and computes the loaded curve, bark surface and foot anchors. `tree.cjs` draws the fork, attached sprays and grain. `birds.cjs` contains the two silhouettes, facial discs and feet. `plumage.cjs` draws the feather groups.
- `print.seed` fixes the ink and paper marks. `print.grain` sets the intensity of the shared paper tooth (0–1). `print.cjs` and `drawing.cjs` contain the print and SVG drawing routines.

Direct edits to the SVG live in that file. To preserve those edits when regenerating from code, supply a different SVG output name.
