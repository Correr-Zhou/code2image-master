# Shelter at 03:10

An original triangle-mesh illustration. All geometry, materials, assembly and camera placement are generated from the Python sources. The included C++ renderer uses a triangle BVH, sampled area lights, diffuse occlusion and reflected rays. There are no linked textures or downloaded models.

## Render

Use CPython 3.12.3, the Python packages pinned in `requirements.txt`, and GNU C++ 13.3.0 with its matching libgomp OpenMP runtime. On Debian/Ubuntu the compiler package is `g++-13`. The command `g++` should select that compiler. Build products and the intermediate mesh are placed in a temporary directory.

```sh
python -m pip install -r requirements.txt
python render.py rendered.png
```

The default canvas is 2560 × 1440. To check a modeling change quickly, use `python render.py preview.png --width 960 --samples 2 --light-samples 2`. Thread count can be set with `SHELTER_THREADS`. Each image sample has its own deterministic seed.

## Edit

- `parameters.json` controls the camera (eye, aim, vertical field of view in degrees), chassis position in metres, chassis and head yaw in degrees, shell paint in sRGB hex, light strength, exposure, awning projection, rain density and seed. Chassis height zero puts the tires on the pavement.
- `courier.py` models the rounded chassis, wheel profiles, sensor pivot, wrapped parcel and restraints. The load, mounting pad and wheel assemblies use chassis-local coordinates.
- `shop.py` describes the shutter, door, canopy fabric, hardware, wall lamp, downspout and plant. `weather.py` places airborne drops and splashes relative to the awning lip.
- `geometry.py` contains the editable mesh generators and transforms. `scene.py` assembles the objects and finite light sources.
- `trace.cpp` sets surface responses, the water boundary and wave normals, visibility, reflected rays and denoising. `render.py` handles the build and PNG export, including the title metadata.

The origin is on the sheltered pavement. X follows the façade, +Y points into the street and Z is up. Camera and lighting edits regenerate occlusion, reflections and shadows throughout the frame.
