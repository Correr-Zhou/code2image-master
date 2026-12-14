# Berth Folio

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

An original concept drawing for a reading light that folds back into a sleeper-compartment wall fitting. All mechanical dimensions are in millimetres. The 600 mm wall-to-aisle datum is an installation assumption for this concept.

## Reproduce the print

Use Python 3.10+ and Node.js 18+ with npm. From this source directory, run:

```sh
npm install
python3 draw.py --output final.png
```

The drawing script writes an editable SVG next to its PNG. The rasterizer uses the included Liberation typefaces and does not load system fonts. Its exact package version is in package.json.

Open berth-folio.svg in a vector editor to edit the saved drawing directly. The editable group IDs identify the axonometric, orthographic and folding-sequence views.

## Edit the geometry

Change the case width and height, leaf width and pitch, pin offset, panel thickness or aisle datum in parameters.json. The section uses a rigid-body rotation for each leaf about the wall pin or a book hinge offset below the diffuser plane. The viewing angles, annotations, panel layout and large-group names live in draw.py.
