# Where the Dunes Keep the Day

An original soft pastel landscape constructed from a metre-scale dune heightfield, projected native Bézier drawings and seeded dry-pigment marks. All geometry is in the Python source. The title is embedded in the PNG.

## Render

Use Python 3.12.3. From a copy of this directory, run

```sh
python -m pip install -r requirements.txt
python -B paint.py --output render.png
```

The default render is 2560 × 1440 RGB. It reads only the adjoining source files and parameters. A different parameter file can be supplied with `--parameters FILE`. A scaled preview can be made with `--width 1280`.

## Edit

`parameters.json` contains the selected camera, fox ground position and scale, sky and sand colours, fox coat, grass colours and density, pastel pressure, paper tooth, and deterministic seed. Density 1.0 retains the painted grass colonies. Pressure and tooth 1.0 retain the selected deposits. Small changes of about 0.1 are a useful starting point.

The base dune sections and metre-scale cameras are in `scene.py`. The selected saddle and colony footprints are in `shoulder.py`. The sea, cloud banks, sand plane colours and stick strokes are in `land.py` and `atmosphere.py`. Individual leaf arcs, plumes and wind pockets are in `marram.py`. Edit the animal's contours in `forms.py`, its colour planes and pelt drawing in `vulpes.py`, and the projected support and depth ordering in `construction.py`. The paper and dry-stick functions are in `pigment.py`.

`python -B paint.py --construction --width 864 --output layout.png` renders the selected spatial construction for checking contacts after a geometry edit.
