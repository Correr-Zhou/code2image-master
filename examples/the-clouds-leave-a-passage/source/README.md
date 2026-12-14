# The Clouds Leave a Passage

An original code-drawn Chinese ink landscape. The native drawing is Python, with editable terrain profiles, bridge geometry, pressure strokes and articulated trees. All pigment, paper and figures are generated locally.

## Rerun

Use Python 3.12.3. From this directory, run the following commands.

```sh
python3 -m pip install -r requirements.txt
python3 -B paint.py final.png
```

The default publication canvas is 2560 × 1440 RGB. The optional positional argument selects the output filename.

## Edit the painting

- In `parameters.json`, `paper_rgb` and `carbon_rgb` set the paper and concentrated ink colors. `ink_concentration` multiplies the deposited tone, `cloud_depth` controls atmospheric attenuation, and `granulation` controls pigment variation. A value of 1 restores each original setting. The seed controls paper grain and damp air.
- In `geography.json`, each ridge retains its crest, foot, depth, thickness and ink load. The camera, both deck ends and the projected trail sections are editable. Terrain and trail coordinates use a 1200 × 675 reference plane with depth in the same units. The bridge endpoints are stored in world space. Camera entries give yaw and pitch in degrees, magnification, then horizontal and vertical framing offsets.
- `geometry.py` projects world coordinates and solves the cutter’s joints. `paint.py` builds the plank, figure, route and final composite. `outcrops.py` holds the individual rock ledges. `stone.py` settles ink inside the damp areas. `trees.py` places and draws the pines and winter branches, and `river.py` places the exposed stones.

The ledges, trees and trail share their mountain’s projection. Redrawing a mountain profile can also call for moving its trail or outcrops. All these relationships remain in the native source.
