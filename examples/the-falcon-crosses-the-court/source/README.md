# The Falcon Crosses the Court

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

Original unlettered miniature, 2560 × 1440. Open `court.svg` in a vector editor to adjust the paths, clipped areas of pigment, tiled surfaces and named figure groups directly. All drawing geometry is embedded in the SVG.

The arrangement draws on the early Safavid Tabriz convention of combining an upturned court with upright architectural elevations. The pool rim, garden coping and arcaded balustrade direct the eye between the falconer and the gallery. The local collection reference is *Prince in a Garden Courtyard*, attributed to Tabriz, about 1525–30, opaque watercolor, ink, gold and silver on paper. [The Metropolitan Museum of Art, object 446160](https://www.metmuseum.org/art/collection/search/446160)

## Rebuild from the drawing code

Use a fresh working copy of this directory. The tested runtime is Python 3.12.3 (standard library only) and Node.js 22.22.3. The rasterizer is `@resvg/resvg-js` 2.6.2 with its matching 2.6.2 platform binding. The tested binding is `@resvg/resvg-js-linux-x64-gnu`.

```sh
npm install
python3 -B paint.py
```

The default command writes `final.png` and the rebuilt `final.svg` in the working directory. To specify both output paths, run `python3 -B paint.py output.png output.svg`. To render a manually edited native file directly, run `node raster.cjs court.svg output.png 2560`.

## Edit the composition

- `parameters.json` sets the pigment colors, seeded variation, camera, falcon scale and spatial anchors. The authored coordinates use a 1280 × 720 drawing field. The delivered SVG and PNG use a 2× publication scale.
- `geometry.py` maps X across the court, Y toward the viewer and Z upward. Keeper, falcon and witness anchors are XYZ triples. The pool uses left, back, right and front plane coordinates. The camera array sets horizontal shear, depth rise, back-wall baseline and magnification.
- `figures.py` develops the two solved poses into folded garments, exposed hands, glove and headgear. `falcon.py` builds the wings, barred feathers, face and loose jesses.
- `court.py`, `palace.py`, `garden.py` and `objects.py` draw the inhabited planes and their contents. `ornament.py` defines the border, brocades and tile pieces. `paint.py` assembles the elements and page surface.
