# Before the first shift

Original pixel illustration. Render from this directory with Python 3.12.

```sh
python3 -m pip install -r requirements.txt
python3 render.py final.png
```

The drawing resolves at 320 × 180 logical pixels. The default output scales each logical pixel into an 8 × 8 square with nearest-neighbor sampling.

Edit the named colors, snow seed, camera eye/target/focal length and integer enlargement in `parameters.json`. The final composition uses the supplied dimensions and camera. The camera is in metres, looks at a ground-level switching yard and projects onto the logical pixel grid. Large viewpoint changes can reveal the rear of stage scenery.

`pixels.py` rasterizes solid faces and connected pixel strokes with a depth buffer. `ground.py` constructs the routes and turnout, directional lamp footprint and cast shadow. `setting.py` draws sky, masts and wire spans, depot, manual switches and crested banks. `vehicle.py` holds the editable wheel, car body, glass, running gear, crane and collector geometry. `render.py` composes the original native groups.
