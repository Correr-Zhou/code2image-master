# The Winter Conservatory

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

A code-drawn line etching. The layered vector plate is in `conservatory.svg`. Open it in a vector editor to adjust individual strokes. The program constructs the same geometry in metres, projects it through the chosen camera, then takes a seeded paper impression. The PNG is 2560 × 1440.

## Rerun

Use Python 3.12 and Node.js 22. In this directory run

```sh
python -m pip install -r requirements.txt
npm ci
python -B draw.py
```

The command writes `final.png` in the current directory. To save a newly generated vector plate as well, run `python -B draw.py --svg edited.svg --output edited.png`. Draw.py regenerates the artwork from its parameters. To rasterize hand edits to an SVG, run `node raster.cjs edited.svg edited.png 2560` and then `python -B -c "from impression import impress; impress('edited.png')"`.

## Edit

- `parameters.json` holds the camera, screen position and aperture, bay spacing, palm attachment and lowest-frond rise, leaflet count, paper and ink colours, sunlight direction and paper grain. Positions and lengths use metres. The light shear is horizontal displacement per metre of height.
- `geometry.py` holds the shared spatial construction and cantilever curves. The low frond's free end is the final entry in `fronds`. After moving the plant or screen, check their projected clearance.
- `glasshouse.py`, `ironwork.py` and `environment.py` draw the fabric of the building, flagged walk, winter trees and calculated cast shadows. `plants.py` and `botany.py` draw the beds, bark, rachises, pinnae and fern fans.
- The SVG retains native groups and text. The bundled Liberation Serif Italic face can be installed for editing the title. The rasterizer loads the supplied font directly. Its license is in `assets/`.
- `impression.py` applies the paper surface to the raster impression. The vector holds the individual ink marks.

The pinned Python packages are in `requirements.txt`. The exact resvg rasterizer and platform bindings are in `package-lock.json`. Tested in CPython 3.12.3 and Node.js 22.22.3 on Linux x86-64.
