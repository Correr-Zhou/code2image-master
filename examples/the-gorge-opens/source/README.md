# The Gorge Opens

From this directory, run the following command with Python 3 and GNU g++ available on PATH.

```sh
python3 -B render.py final.png
```

The command compiles the paper renderer in a temporary directory and writes the 2560 × 1440 PNG. It uses Python's standard library. The tested toolchain is listed in dependencies.json.

Edit parameters.json to change the paper stock, camera, light, left-bank sheet elevations, bridge width or camber, or the placement and height of tree groups. Dimensions are in centimetres. Each tree entry supplies x, y, height, rotation in radians and the stock color in sRGB hexadecimal. Keep the leaf heights ascending and the top rim close to the bridge station.

sculpture.py contains the editable geometry, including the cut contours, right-bank fold stations, hinged sheets, folded bridge strips and river marks. trace.cpp computes two-sided visibility, shadowing from the area light, ambient occlusion and fibre texture. The render is deterministic.

For a smaller working proof, run `python3 -B render.py proof.png --width 960 --samples 32`.

For a 3D editor, run `python3 -B export_mesh.py`, then open `sculpture.obj` with `sculpture.mtl` in the same directory. The mesh has separate objects for the banks, bridge, bearings, river, trees, stones and table. It uses centimetres and Z up. The publication renderer uses the procedural geometry in sculpture.py. After changing the parameters or cuts, run `python3 -B export_mesh.py` to update the mesh copy.

Rendering uses OpenMP. On a multicore machine, `OMP_NUM_THREADS=32 python3 -B render.py final.png` matches the replay manifest. Set the thread count to suit the machine; per-pixel sampling is independent of thread count.
