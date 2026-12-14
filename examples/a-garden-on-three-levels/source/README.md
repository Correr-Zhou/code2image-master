# A Garden on Three Levels

The native drawing is a small Python scene in metres. The camera looks along a space diagonal, giving the three world axes equal foreshortening. The renderer projects the authored faces and bent strokes, resolves their depth, and samples a second orthographic depth map for cast shadows. The title lives in the PNG metadata.

## Render

Use Python 3.12.3 with NumPy 1.26.4, Pillow 11.1.0 and a C++17 compiler available as `c++`. The verified compiler is GNU C++ 13.3.0 on x86-64 Linux. The default render takes several seconds and writes a 2560 × 1440 RGB PNG. From this directory run

```sh
python3 -m pip install -r requirements.txt
python3 -B draw.py --output garden.png
```

The script builds the triangle rasterizer in the system temporary directory. All drawing geometry and colors are local. The renderer requires no external assets, fonts, 3D application or network service.

## Edit

- `parameters.json` sets the three roof elevations, isometric viewing direction, palette, light direction, planting seed, frame margins, supersampling and outline strength. Preserve equal absolute camera components for an isometric view.
- `scene.py` lays out the roof wings and gardeners. `architecture.py` constructs the slabs, windows, paving, parapets and stairs.
- `waterworks.py` draws the glazed tank and pump, runnels, gravity-driven spills and bridge.
- `planting.py` defines the tree, crop beds, vines, flowers, potting table and harvest basket. `gardeners.py` sets the working targets and articulated figures.
- `geometry.py` builds surfaces and strokes and handles camera, lighting and raster compositing. `raster.cpp` performs the triangle depth tests.

For a smaller preview use `python3 -B draw.py --width 1024 --output preview.png`.
