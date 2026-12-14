# The Windfall

An original, deterministic oil-pastel drawing on a 2560 × 1440 canvas. All geometry, color fields and marks are generated locally from the source in this directory.

## Render

From this directory, with Python 3.12 and a C++17 compiler available as `c++`, run

```sh
python -m pip install -r requirements.txt
python -B paint.py --out final.png
```

The verified Linux x86-64 environment uses CPython 3.12.3, NumPy 1.26.4, Pillow 11.1.0 and GNU C++ 13.3.0. The two C++ libraries compile automatically into the system temporary directory. For a clean build, set `TMPDIR` to an empty writable directory before running the command.

## Edit

Start with `parameters.json`. The camera array contains the eye position, look-at point and horizontal span at the look-at point. The slope pair specifies rise per unit along the two ground axes. The light vector points from the scene toward the sun. The wind multiplier bends the sheet's fixed-length fibers. The stone palette takes six-digit RGB values. `mark_scale` changes pastel stick size and `rind_warmth` changes the extent of the red blush. A different seed repaints the cobbles and the individual marks.

`scene.py` defines the crate planks and slivers, stone courses, packed and rolling fruit, sheet, torn flesh and impact stone in shared world coordinates. `guide.py` and `raster.cpp` project their visible planes and cast shadows. `paint.py` shapes the color and direction fields for each material and applies the grain. `pigment.cpp` lays down the curved, pressure-sensitive strokes and mixes them with the color under the stick.

The default seed and parameters rebuild the delivered painting. You can supply another parameter file with `--params path/to/settings.json`.
