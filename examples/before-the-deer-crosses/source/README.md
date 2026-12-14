# Before the Deer Crosses
The editable SVG is the master for the animal, rocks, banks and river marks. Its viewBox uses 960 × 540 drawing units. Change a path or a group's fill directly. The seeded finish is regenerated from the same paths. Adjust the intensity and localized loss basins in parameters.json. Coordinates and radii in that file are fractions of the whole width and height.

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

With Python 3.12 and Node.js 24, install the declared local dependencies with `python -m pip install -r requirements.txt` and `npm install`. Run `python render.py final.png` from this directory. The default canvas is 2560 × 1440.

The Dunhuang Academy's account and detail of the Nine-Colored Deer on the west wall of Mogao Cave 257 informed the shapes and surviving palette. https://www.dha.ac.cn/info/1425/3548.htm

To regenerate the SVG from the editable Python geometry, run `python paint_geometry.py`. Direct SVG changes are rendered as saved; only run the generator when you intend to replace the SVG with its parametric version.
