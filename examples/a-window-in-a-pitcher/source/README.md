# A Window in a Pitcher

From this directory, run the following command to render the 2560 × 1440 painting. The command compiles the scene in a temporary directory and writes the resulting PNG one directory above the source.

```sh
python3 render.py --output ../final.png
```

The reference toolchain is GNU g++ 13.3.0 and CPython 3.12.3 with zlib 1.3. The scene uses C++17 and the Python standard library. The exact versions and compiler flags are in `dependencies.json`. Set `CXX` to choose a C++ compiler executable.

## Editing the still life

`parameters.json` controls the camera, degree-valued vertical field of view, window depth and opening, spacing and phase of the cobalt uprights, light direction, water height, shell thickness, refractive indices, and subpixel samples. Positive Y is up and positive Z points toward the camera. One scene unit corresponds to ten centimetres. The fill height is measured up from the sill. For this profile, keep the fill between 0.23 and 1.93 and the wall thickness between 0.035 and 0.085.

`pitcher.cpp` contains all of the native geometry. The meridian and pouring lip are built in `shell` and `vesselPoint`. The spline in `handle` is attached to the outer wall at its ends. `windowColor`, `exterior` and `floorColor` paint the frame, view and stone in world coordinates. The same geometry supplies the optical paths in `trace` and the light deposited on the sill in `makeCaustic`. Editing a wall, aperture, water or lighting control recalculates those paths on the next render.

For a small working render, use `python3 render.py --width 800 --samples 2 --output ../preview.png`. All materials and details are drawn procedurally with fixed sampling.
