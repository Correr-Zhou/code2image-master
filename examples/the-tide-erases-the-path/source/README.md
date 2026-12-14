# The Tide Erases the Path.

This original code-drawn monotype uses an inclined beach, an alternating walk and a shallow, irregular swash front. The plantar relief and accumulating water share the same ground coordinates. A directional wiping pass develops the film of ink, which transfers under varying pressure onto the paper.

## Render

Use CPython 3.12.3 and the package versions in `requirements.txt`. From this directory, with a virtual environment active, run

```sh
python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -B print.py --output final.png
```

This produces the 2560 × 1440 RGB PNG. All shapes, textures and pigment marks are generated from the source. The orientation shown in the parameters is the orientation of the finished impression.

## Edit

`parameters.json` contains the camera (eye, target and horizontal field of view), path anchors, stride, lateral step offset, foot length, shoreline, beach slope, ink colors, transfer pressure, seed and paper margins. World coordinates use metres. Positive Y points seaward. Increasing `tide_advance_m` moves the leading film farther inland. Keep swash X anchors increasing. Transfer pressure is a normalized range from 0 to 1.

`coast.py` holds the contact outlines, toe pockets, walking spline and projection. `marks.py` draws the pressure relief, local scour, cloth strokes and foam cells. `surface.py` inks the sand and water and transfers the plate to paper. Alter its gesture list to reshape the broad wipes. `print.py` assembles the plate and writes the titled PNG.
