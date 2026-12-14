# The Waystation Above the Cloudline

Use 64-bit CPython 3.12 in a virtual environment. The scene uses a CPU renderer and requires no window, GPU, external assets or network connection once the four pinned wheels are installed.

```sh
python -m pip install -r requirements.txt
python -B render.py final.png
```

The camera looks down the positive X direction of the station. Dimensions in `kit.py` are metres. Y is up. Edit the reusable deck, rail, stair, fixture, shelter and machinery definitions there. The scene parameters are in `parameters.json`. `clouds.py` integrates sunlight through the procedural cloud layer. `atmosphere.py` supplies the deterministic noise and preview sky. `machinery.py` defines the suspended car, and `finish_kit.py` models the roof seams, joinery, hardware and fixtures. `render.py` transforms the triangles, establishes their visibility and light, then encodes the landscape PNG.
