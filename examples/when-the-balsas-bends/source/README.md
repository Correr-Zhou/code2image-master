# When the Balsas Bends

Use Python 3.12 with NumPy 1.26.4 and Pillow 11.1.0. From this directory run

```sh
python -m pip install -r requirements.txt
python -B render.py final.png
```

The default image is 2560 × 1440. The title is metadata only. Change the earth, water, leaf or ink colors, bark ground or abrasion in `parameters.json`. The seed controls material variation. The original river knots, open field ledges, hills and camera are in `land.py`; the formal shoulder, groups of boulders and plants are in `render.py`. `plants.py` draws native branched plant shapes. `paint.py` lays strokes and models the interlocked sheet, local pigment coverage and regional losses. No external image assets or fonts are needed. For a lower-cost preview run `python -B render.py preview.png --width 1000`.
