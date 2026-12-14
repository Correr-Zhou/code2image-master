# The Flock Through the Pass

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The native source is Python geometry. It uses a projected XY terrace with Z up, and a two-dimensional cartoon drawn at twice its nominal 1000 × 540 size. The loom samples it into a table of colored warp ends and weft picks, builds the yarn surface, then maps it onto a loaded hanging. All drawable elements are generated here.

## Reproduce the PNG

Use CPython 3.12.3. In a fresh copy of this directory, run the following commands.

```sh
python -m pip install -r requirements.txt
python render.py --output final.png
```

The second command writes the 2560 × 1440 PNG. The title is stored in PNG metadata. The work has no visible lettering.

## Edit

- `parameters.json` controls the scene and the loom. The camera values are azimuth, elevation, scale and projected origin. Each cypress is [x, y, height, width]. Each sheep is [x, y, heading in degrees, scale]. Positive Y advances toward the viewer. Keep the two collections in their declared order to preserve the individual colors and poses.
- The palette supplies the key sky, cypress, fleece, terrace, cloak and border yarns. Related shades and purpose-drawn details are in `landscape.py`, `flock.py` and `cartoon.py`.
- `cloth` sets warp-end and pick counts, framing, suspension spans, sag and fringe length in pixels. The default grid has 820 ends and 391 picks. `textile.pattern_grid` returns its editable row-major RGB array before yarn shading and draping.
- `geometry.py` contains native splines, projection and the two-link solutions for the shepherd's limbs. `textile.py` sets interlock width, weft relief, dye-lot variation and the deformed edges. The seed in the parameter file fixes the material variation.

## Edit the vector cartoon

Open `cartoon.svg` in a vector editor. It has separate named groups for individual sheep, trees, shepherd, land, shadows, plants and border. To weave an edited cartoon, export the full page as a 2000 × 1080 RGB PNG and run `python render.py --cartoon your-edited-cartoon.png --output final.png`. For a parameter or code edit, use the ordinary render command. Run `python export_svg.py` to regenerate the SVG from the native geometry.
