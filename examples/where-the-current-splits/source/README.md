# Where the Current Splits

Run with Python 3.12.13 and the packages pinned in requirements.txt.

```sh
python3 -m pip install -r requirements.txt
python3 render.py --output render.png
```

The default is the complete 2560 × 1440 RGB mosaic. The source needs no artwork, image assets, fonts or network access for rendering. The PNG title is embedded as metadata.

Edit settings.json to change the two trout spines (tail to snout, in logical picture units), their half widths, elevations, colors, or tail allowances. The rock array gives the center x and y and the two footprint radii. Its position and dimensions also control the physical streamlines. Changing the random seed re-cuts individual tesserae. The grout setting scales the joint widths. The camera name selects a projection in the CAMERAS table. Fish paths, eyes, outlines, fins and projected shadows all use the same local coordinates.

The drawing uses a 1000 × 562.5 logical field. In render.py, water() places current-following pieces, stone() forms the mineral courses, and fish() lays each body and its fins. watercolor() defines colors for the riverbed. tile() cuts the pieces, chips corners and sets facets. finish() projects the shadows onto the bed and adds surface grain before the final PNG is written. Reduced study and construction sizes are preview modes.
