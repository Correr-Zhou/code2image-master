# The Watchmaker’s Midnight

A deterministic 2560 × 1440 RGB mezzotint proof. All geometry and surface marks are generated from the included source. The title is embedded in the PNG.

## Rerun

Use Linux with CPython 3.12.3 and a C++17 compiler available as `g++`. The verified compiler is GCC 13.3.0. Install the exact Python dependencies from `requirements.txt`. From a clean copy of this directory, run

```sh
python3 -m pip install -r requirements.txt
python3 -B render.py --output final.png
```

The native triangle rasterizer compiles into the system temporary directory. It requires no third-party C++ libraries. All lettering and ornamental cuts are original paths.

## Edit the plate

- `parameters.json` controls the dimensions, paper and ink RGB values, camera, directional light, lid opening, loose-wheel position, rocker seed, grain amplitude and burnishing strength. Values of 1.0 preserve the proof’s grain and burnish. Camera angles are degrees, `span` is the visible width in case radii, and `cx` and `cy` place the case center as fractions of the frame.
- `geometry.py` contains the folded cloth, case and lid profiles, hinge barrel, crown, bow and toothed wheels. The case radius is one unit. The cloth height sets the loose wheel’s support.
- `movement.py` defines the wheel train, ratchets, balance and hand-shaped bridge outlines. `engraving.py` draws the lid’s turning, hallmark and case number and the foliate cuts in the bridges.
- `light.py` projects the camera and light through the same geometry using `raster.cpp`. `finish.py` adds the settings, spring and fittings, scrapes tone within each visible surface, then varies residual burr against the ink and paper colors.

For a quick working proof, run `python3 -B render.py --width 960 --output small.png`. The full-size default preserves the intended grain scale.
