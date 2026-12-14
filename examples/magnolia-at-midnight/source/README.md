# Magnolia at Midnight

A native, deterministic Python drawing for a 2560 × 1440 mother-of-pearl lacquer design. The shapes, reflected colors, cuts and ground are generated from the accompanying source. There are no image inputs.

With Python 3.12, run the following from this directory.

```sh
python3 -m pip install -r requirements.txt
python3 -B render.py magnolia.png
```

Edit `geometry.py` for branch centerlines and widths, blossom positions, petal shapes/orientations and the three loose tepals. Coordinates use a 1280 × 720 design field, with y increasing downwards. The per-tepal sequence is the visible stacking order, from rear to front. `render.py` holds the editable Bézier outlines for three shell blanks and the details of buds, carpels and branches. `nacre.py` maps each piece into longitudinal and crosswise coordinates, then evaluates the contours and reflected color within those cuts.

In `parameters.json`, `shellFlash` controls the strength of the nacre colors, `seamWidth` is the lacquer kerf in design units, and `surfaceSheen` controls the broad reflection across the polished ground. `lacquerRGB` sets its three base channels. The seed controls repeatable small marks. For a smaller proof, run `python3 -B render.py proof.png --width 896`.

