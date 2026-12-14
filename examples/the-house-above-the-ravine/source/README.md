# The House Above the Ravine

Use CPython 3.12 with NumPy 1.26.4 and Pillow 11.1.0. From this directory, install the versions in requirements.txt and render the image.

```sh
python3 -m pip install -r requirements.txt
python3 render.py --output final.png
```

The default output is 2560 × 1440 pixels. Edit the species colors, grain seed, figure contrast or joint intensity in parameters.json. Use the same aspect ratio when changing the resolution. Pass a different parameter file with `--parameters`.

spatial_scene.py holds the original 3D coordinates, station anchors and camera projections. landscape.py constructs the chosen view and shapes the valley opening. picture.py contains the final cut outlines, shared house geometry, planting and the drawing order. render.py fits the pieces, draws each directional veneer and writes the PNG. Each piece is editable in source. Moving a terrain edge can affect the visible stairs and will reveal or conceal any piece below it in the stack.
