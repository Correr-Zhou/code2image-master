# The After-Hours Radio

From this directory, run the following command on Linux with Python 3 and a C++17 compiler with OpenMP support.

```sh
python3 render.py --output ../final.png
```

The script builds the CPU renderer in a temporary directory and writes the finished 2560 × 1440 RGB PNG. The original uses GCC 13.3.0 and CPython 3.12.3. Exact reference versions are in `dependencies.json`. All geometry and surface treatments are generated locally. The renderer uses repeatable per-pixel sampling.

## Editing the photograph

Each line of `parameters.txt` holds one setting and its numeric value. The scene uses millimetres, with the front of the radio facing negative Y and the tabletop at Z = 0.

| Parameter | Effect |
| --- | --- |
| `az`, `el`, `distance` | Camera azimuth and elevation in degrees and distance to its target in millimetres |
| `target_x`, `target_z`, `frame` | Aim point and horizontal field width at the subject |
| `enamel_r`, `enamel_g`, `enamel_b` | Cabinet base reflectance in linear RGB, from 0 to 1 |
| `strip_height`, `strip_power` | Height in millimetres and radiance multiplier of the graded stripbox |
| `station` | Needle travel across the tuning scale, from 0 to 1 |
| `knurl_count` | Diamonds around the circumference, from 50 to 220 |
| `hole_pitch` | Centre spacing of perforations in millimetres. The hole radius and stagger follow this value. Values from 1.6 to 3 work at publication scale. |
| `width`, `grid`, `exposure` | Image width, sampling grid per pixel edge, and linear exposure. Height follows the 16:9 frame. The original uses 25 subpixel samples. |

The body sections, recessed driver, radio scale, lathe profiles, antenna, side controls and lights are in `model.hpp`. The diamond grip and punched apertures are in `details.hpp`. The timber, enamel and spun-metal finishes are in `surfaces.hpp`. Camera and shading are in `radio.cpp`, with mesh construction and ray intersections in `render.hpp`. Reflections and shadows are recalculated when the parts or camera move.

For a quick editing preview, copy the parameter file, set `width` to 800 and `grid` to 2, then pass its path with `--parameters`. Set `OMP_NUM_THREADS` to limit CPU workers. `CXX` selects the compiler.
