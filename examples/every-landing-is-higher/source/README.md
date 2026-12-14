# After Hours

A book-lined reading room opens onto both ends of an ascending four-flight stair. Three opal lamps mark the landings. The original image contains no lettering.

Use Python 3.11 with the exact packages in requirements.txt. From this directory run:

```sh
python -m pip install -r requirements.txt
python render.py --output final.png
```

The default result is a 2560 × 1440 RGB PNG. For a faster 16:9 preview use `--width 960`. The drawing is complete in these files and uses no external images, fonts or 3D assets.

Edit **parameters.json** for the stair width, rise allocated to each flight, camera, color accents, directional light and grain seed. Keeping the default camera preserves registration of the two room thresholds. The four rises determine their world-space separation. Architecture, landing coordinates, treads and recessed support galleries are in **architecture.py**. **fittings.py** constructs the cabinet fronts, glazing, bindings, furniture details, parquet and rug. **illumination.py** casts directional shadows from the same triangles and applies the lamp light and print grain.

The renderer projects editable world geometry into a depth buffer, shades it at the working resolution and downsamples it for publication. The independent hand-drawn alternative and camera evidence are study materials outside this source directory.
