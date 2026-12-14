# The Weight of the Bell

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

An original wordless illustration, drawn in an editable 1280 × 720 coordinate space and delivered at 2560 × 1440. All paths, projected surfaces and pen marks are generated locally.

## Render

The verified environment is CPython 3.12.3, Node.js 22.22.3 and `@resvg/resvg-js` 2.6.2. Python uses its standard library. The Node package supplies the matching native rasterizer for the host platform. Run these commands in this directory.

```sh
npm ci
node render.cjs final.png
```

The default render regenerates the plate from the Python drawing code and writes the PNG to the named path. In the supplied workspace, the prepared Node dependencies are already available.

## Edit

- **Grouped vector artwork.** Open `artwork.svg` in a vector editor. To render that file after editing paths, run `node render.cjs final.png artwork.svg`.
- **Parameters.** `parameters.json` holds the ink and paper colors, bronze and scarf accents, camera, swing angle, wheel radius in metres, tangent slope, direction of sunlight, hatch density and deterministic seed. The selected values reproduce the delivered plate. Small changes around these values suit the authored contours.
- **Native geometry.** `construction.py` sets the bell profile, common projection, wheel tangent, joint targets and two-link limb solutions. `metal.py` draws the wheel, headstock, bronze casting, frieze, cavity and clapper. `ringer.py` fits the inked clothing, face and fingers to the pose. `tower.py` draws the ashlar, framing, gallery and town.
- **Regenerate the editable SVG.** Run `python3 -B paint.py artwork.svg` to replace the SVG with a fresh drawing from the parameters and geometry. Manual vector edits can be preserved under a separate filename.
