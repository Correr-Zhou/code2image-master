# The First Blossom

Python 3.12.13 was used for the publication render. Install the exact package versions in requirements.txt in a Python environment, then run from this directory.

```sh
python -m pip install -r requirements.txt
python render.py --output rendered.png
```

The default output is an RGB PNG, 2560 × 1440. Use `--width 960` for a lighter proof. Rendering at a different density resamples the clay and its fine glaze crazing.

Edit `parameters.json` to move the bough control points (x, y, half-width), growth knots (x, y, radius, direction in degrees), or closed buds (attachment reference x, y, radius, direction, bough index). Each bud is anchored to its bough's generated medial curve. The flower's center and radius are under `flower`. The camera contains yaw, pitch, roll, scale and two center coordinates. The field color, light direction and pooling strength are independent material controls. The width of the unprojected composition is 1000 units.

`geometry.py` contains the original relief surfaces, carved grain, calyx scales, petal contours and stamens. `fracture.py` cuts the dead end across the main bough. `shading.py` derives ray visibility, light, glare, crackle and pooled glaze from the surface and projects it from the selected camera. No external image assets are needed.
