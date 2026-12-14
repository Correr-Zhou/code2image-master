# Last Stop, in Miniature

The scene is drawn procedurally in Python. Its native geometry consists of the mesh surfaces, sweeps, profiles and assemblies in `geometry.py`, `model.py` and `fittings.py`. `trace.cpp` photographs those surfaces with perspective rays, cast shadows, glazing and local lights. `render.py` applies lens focus, highlight bloom and the film response. All geometry and materials are generated locally.

## Rerun

The reference render uses CPython 3.12.3, GNU g++ 13.3.0 with OpenMP, and the exact Python distributions pinned in `requirements.txt`. From this directory, using a Python environment with these dependencies, run

```sh
python -m pip install -r requirements.txt
python render.py final.png
```

The output is a 2560 × 1440 RGB PNG. The program compiles its C++17 renderer and generates its intermediate triangle, colour and depth buffers in a temporary directory. The seeded sampling is independent of the number of OpenMP threads. A smaller preview can be rendered with `python render.py preview.png --width 960 --samples 3`.

## Editing

`parameters.json` holds the camera position around its target, horizontal frame width, focal point, depth-of-field strength, paint colours, carriage and shelter centres, gauge, practical light intensity, exposure and deterministic seed. Dimensions in the model are prototype metres. Divide a length by the scale denominator of 76 to obtain its physical model length in metres. For example, the 1.435 m gauge becomes 18.88 mm between rail centres. The rail-centre interval includes the rail profile approximation.

The rail direction is +x and z is up. Tram and running-gear positions share the tram centre and gauge. The roof, bench and shelter lamp share the shelter centre. To reshape the car, edit its ring profiles in `carriage()` and their matching exterior fittings in `carriage_joinery()`. Terrain scatter is reproducible from the saved seed.
