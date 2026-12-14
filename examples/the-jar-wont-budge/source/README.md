# The Jar Won’t Budge

An original parametric miniature. Each mesh, clay inlay, fruit, label mark and set prop is constructed by the source code. The scene uses a deterministic CPU ray tracer with sampled area light, contact occlusion, refraction through the glass and depth-dependent lens blur.

## Render

Use Python 3.12.3 and GNU g++ 13.3.0 with OpenMP on Linux. The exact Python package versions are in `requirements.txt`. From this directory, run

```sh
python -m pip install -r requirements.txt
python paint.py final.png
```

The renderer compiles into a private temporary directory. It needs write access to that directory and to the requested PNG destination. No graphics context, image assets, fonts or network connection are used during rendering. The default image is 2560 × 1440. For a quick working view, run `python paint.py working.png --width 960 --samples 12`.

## Edit

- `parameters.json` sets the camera position and target, framed width, lamp position, body and preserve colours, lid colour, scarf colour, fingerprint relief and shadow sampling. World coordinates use X across the bench, Y toward the lens and Z up.
- `art.py` holds the head transform, facial inlays, tail, torso, foot anchors, both bent arms and the fingers curled along the jar. `JX` and `JY` locate its vertical axis. Edits to the jar position also require adjusting the arm and wrist control points to maintain contact.
- `details.py` sculpts the pressure marks, neckerchief folds, toes, whiskers, inner preserve, glass, stamped lid, cherry seal and kitchen. The footprint and hand contact marks use the same coordinate space as their host forms.
- `model.py` converts the control curves, swept profiles, patches and solids into smooth-shaded triangles. `render.cpp` traces the visible skin of each form and evaluates materials, glass, lighting and shadows. `draw.py` handles temporary files and the lens pass.
