# The Rice Fields Hold the Sky

An original procedural watercolor. All shapes, pigment fields and paper marks are drawn by the Python source. The default output is an RGB PNG measuring 2560 × 1440. Its title is embedded in the PNG metadata.

## Render

In a Python environment with the versions pinned in `environment.yml`, run the following from this directory.

```sh
OPENBLAS_NUM_THREADS=1 python -B paint.py --output final.png
```

To create the environment with Conda, run `conda env create -f environment.yml` and `conda activate rice-fields-watercolor`. The render runs on the CPU and needs no external image assets, fonts or network access.

## Edit

- `parameters.json` contains the canvas dimensions, palette in 8-bit RGB, paper seed, mist density, camera and terrace step height. The camera array gives eye x, height, eye z, yaw, downward pitch and horizontal field of view. Distances are metres and angles are degrees.
- `takeoff_xz_m` places the last foot contact on the cultivated slope. The bird and its mirror move with that point. `egret_scale` changes the flight silhouette and `ripple_age_seconds` changes the projected wave radii.
- `spatial.py` contains the camera and the editable elevation function that shapes the two spurs and the central basin. `fields.py` cuts the terraces from the elevation field and paints their water, grass crowns, sloping faces and reflected banks.
- `egret.py` contains the individual Bézier contours for the bird, legs, primaries, bill and shadow washes. Positive local x runs toward the bill and positive local y points down.
- `pigment.py` paints the sky, mountain profiles and damp mist passages. Water and sky sample the same painted environment. `vegetation.py` draws the rooted groves, seedlings, stones and grass with their local depth and light.
- `paint.py` assembles the painting and settles its pigment into the paper. To keep an alternate set of controls, copy the JSON and pass its path with `--params`.
