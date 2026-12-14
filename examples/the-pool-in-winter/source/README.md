# The Pool in Winter

An original code-drawn acrylic painting, 2560 × 1440 pixels. All geometry, paint marks and lettering are generated locally.

## Rerun

Use Python 3.12.3. From this directory run the following commands in an environment with pip available.

```sh
python3 -m pip install -r requirements.txt
python3 -B render.py rendered.png
```

## Editing

- **parameters.json** contains the camera, palette, paint seed, west wall, lane centres and cast-shadow direction. Camera and pool positions use metres. The Z axis points up.
- **geometry.py** defines the basin steps, workers' stance and reach, two-link joint solves, and supported curves of the lane divider.
- **grounds.py** paints the floor, waterline, markings, coping and park. **paint.py** places the painted surfaces in perspective.
- **people.py** draws the caretakers' profiles, coats, limbs and grips. **floats.py** turns the fluted floats around the suspended line.
- **render.py** composites the scene and writes the titled PNG. The paint and contact shadows are regenerated together after geometry edits.
