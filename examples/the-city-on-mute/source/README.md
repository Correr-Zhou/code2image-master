# The City on Mute

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The editable master is `city.svg`. The SVG contains individual paths and named groups for the key, bronze bell, supports, damaged signal house and sloping streets. All marks and symbols are original geometry. Edit those paths directly in a vector editor.

## Render

Install Node.js and run these commands in this directory.

```sh
npm ci --no-audit --no-fund
node render.cjs render.png
```

The renderer reads `city.svg` and `parameters.json`. The default width is 2560, and the native 800 × 450 viewBox defines the aspect ratio. The hex-to-hex `inkSubstitutions` map recolors all matching native paths for the PNG. Change its values to experiment with the paper, button, bronze, neighboring street and main masonry. Node 24.16.0 and @resvg/resvg-js 2.6.2 were used for the release.

## Rebuild the original geometry

`draw.py` is the original, standard-library Python generator. It retains the camera projection for the mute pictogram and bronze collar, contour and fracture paths, architectural records, clapper and seats. The `detailSeed` setting affects form-bound material marks. Run `python3 draw.py` to rebuild `city.svg` after editing the generator, then run the Node render command. Regeneration overwrites manual SVG edits. The exact release can be rendered directly from the supplied SVG.
