# The First Ripe Berry

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The native file `painting.svg` contains the completed artwork as editable paths, fills and named groups in a 1000 × 562.5 design space. The exported canvas is 2560 × 1440 pixels. No fonts or linked pictures are needed.

Use Node.js (tested with 24.16.0). From this directory, install the declared rasterizer and export the SVG.

```sh
npm install
node render.cjs final.png
```

To change a single shape, edit `painting.svg` in an SVG editor and run the export again. To alter the generated geometry, edit `generate.cjs` or `parameters.json` and rebuild it first.

```sh
node generate.cjs painting.svg
node render.cjs final.png
```

The parameters include the ground and ripe-berry colors, the two-color brush loads, a deterministic variation seed, and the beak-to-berry interval in design units. The branch anchor for the fruit follows that interval. The generator writes its result to the named SVG and replaces any direct edits at that path. To keep a hand-edited master, choose a different SVG filename when regenerating.
