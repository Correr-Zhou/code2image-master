# The Garden in Negative

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

The original drawing is a Python renderer and an editable specimen in `plate.json`. The output is an RGB PNG measuring 2560 × 1440 pixels. The bundled Liberation Serif Regular and Italic faces retain editable caption text. The font license is in `fonts/LICENSE.txt`.

## Rerun

Use CPython 3.12.3 with the pinned packages. In a copy of this directory, run

```sh
python3 -m pip install -r requirements.txt
python3 render.py --output plate.png
```

The reference render uses the default parameters. To use another parameter file, pass `--parameters my-plate.json`.

## Edit the drawing

- `plate.json` contains the branch spline nodes, individually named blades, camera, light, ink and paper values, caption and random seed. Positions and lengths are in a 1000-unit-wide drawing space. The pigment edge is specified by the four coordinates in `field`.
- Each blade's `anchor` is the xyz point at the woody shoot or free end of its petiole. Its `base` locates the start of the fan. Set `angle` and `span` in degrees, `length` in drawing units and `trans` between 0 and 1 for the fraction of UV light that passes through the tissue. `bow` bends the petiole. `cleft` controls the central rim notch. `curl` sets the bend radius inversely, with `turn` limiting the rolled wing angle in radians.
- `penumbra` changes the spread per unit of height. `vein_strength` controls the extra optical density in the bifurcating bundles. `coating_strength` sets exposure over the sheet.
- `geometry.py` defines surface deformation, torn margins and projection. `lamina.py` draws the venation and tissue. `exposure.py` integrates the two faces of the fold and multiplies transmissions at overlaps. `wood.py` draws the petioles, nodes and fractured bark. `paper.py` develops the exposure on a brushed, fibrous sheet and places the water marks. `render.py` composes the print and sets the title.

All specimen geometry and paper marks regenerate from these files.
