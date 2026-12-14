# The Velodrome Holds Its Breath.

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

From this directory, use CPython 3.12 (the reference render used 3.12.3).

```sh
python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python -B render.py --output final.png
```

The result is the 2560 × 1440 grayscale PNG. The tonal picture prints in two values of ink and paper. The title in the paper margin uses the included FreeSerif Italic font.

## Editing the print

- In `parameters.json`, `camera` contains the eye, aim point, horizontal field of view and roll. Positions use metres, angles use degrees. Each row of `riders` gives the angular position on the bend in degrees, radius in metres, speed in metres per second and pedal phase in degrees. The first entry is the lead rider.
- `pitch` is the lattice period in final pixels. `screen_angle` rotates the entire screen. A ranked periodic cosine spot makes the printed area proportional to the desired darkness. Dark cells join and leave paper holes. The native tone is sampled before screening.
- `margin` and `caption` set the upper/side and lower paper margins in pixels. `title` sets the lettering. Pass a modified file with `--parameters other.json`.
- `arena.py` and `architecture.py` contain the track cross-section, boards, signage and rows of seats. `cycles.py` places the machine and solves its lean and contact shadows. `anatomy.py` draws the cyclist from the bar and crank targets. `geometry.py` contains the two-bone solve and the depth-buffered drawing and light calculations. `printplate.py` exposes the screen and typesetting.

All geometry is generated from these local sources. The font license and full GPL text are included.
