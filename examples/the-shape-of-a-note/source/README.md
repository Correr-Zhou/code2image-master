# The Shape of a Note

An original wireframe rendering of a cello. The publication image is a letterless 2560 × 1440 RGB PNG, with the title embedded in its metadata.

## Rerun

Use Python 3.12.3 and the packages pinned in requirements.txt. From the directory containing this README, run the following commands. The output argument can be any writable PNG path.

```sh
python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python render.py ../final.png
```

All geometry and rendering code are included here. The first render includes Numba compilation time.

## Edit

Change parameters.json to adjust the camera angles in degrees, camera distance in centimetres, framing fraction, rib depth, plate arch height, transverse and longitudinal course counts, stroke scale, hidden-line strength, key light direction or RGB palette. The output width determines the 16:9 frame. Defaults reproduce the submitted artwork. Supply a different parameter file with `--parameters path/to/parameters.json`.

The geometry uses centimetres, with x across the instrument, y from the lower block toward the scroll, and positive z toward the strings. The bottom of the body is y = 0.

- **cello.py** holds the Bézier bout outline, plate arch, neck, fingerboard, tailpiece, pegbox and pegs.
- **plates.py** constructs the pierced belly, domed back, purfling, rib garland and their surface courses. Its edge visibility follows the camera.
- **bridge.py** builds the pierced bridge and the two soles fitted to the belly. Each string bends at a point sampled from its crown.
- **fittings.py** constructs the scroll, nut, saddle, string windings, tailpiece fittings and end-button.
- **engine.py** retains triangles for surface depth and shadow calculations, and separately stores the connected 3D paths used to draw the visible mesh. The rasterizer interpolates depth, color and stroke coverage at each pixel.
- **render.py** assembles the model and writes the PNG.
