# The Orchard on the Stair

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The verified environment uses Python 3.12.13 and Node 24.16.0. Install the pinned Python packages with `python3 -m pip install -r requirements.txt` and the SVG rasterizer with `npm install`. Run `python3 render.py --output final.png` in this directory. Edit orchard.svg directly and run `python3 render.py --from-svg orchard.svg --output edited.png` to retain the plaster finish. When modifying the geometry code, append `--svg orchard.svg` to the normal render command to refresh the vector cartoon.

The painting has a 960 × 540 drawing grid. The camera, native size and the seed and strength of lime-plaster variation are in parameters.json. In scene.py the two-bone solves derive elbows and knees from the fruit, branch, basket and ground contacts. painting.py holds the principal garments, grip order and stone. fresco.py develops the figures' features, woven basket, growing branches, cultivation and mineral paint planes. Rasterization and plaster.py finish the matte surface.
