# Coastal beacon

A native two-ink drawing in Python. Pillow draws silhouettes, ribbons, foam, falling rain and the lantern on a 1280 × 720 working grid. NumPy projects the shared offshore geometry and the beacon light, computes optical depth through the squall and quantizes each cell with a phase-stable 56 × 56 ordered screen. Each working pixel becomes a 2 × 2 block in the 2560 × 1440 indexed, one-bit PNG. The image uses the two palette entries in parameters.json.

## Rerun

The reference render used Python 3.12.13, Pillow 11.1.0 and NumPy 1.26.4. From this directory, with Python and pip available, run

```sh
python3 -m pip install -r requirements.txt
python3 render.py --output final.png
```

## Edit

- `parameters.json` contains the two inks, output and logical grid size, random seed, rainfall density, camera, lamp location, beam direction and spread, and wave settings. Ridge records contain depth, break centre, crest height, alongshore spread, and phase in that order. Geometry uses metres with Y up. The camera record gives the eye, look-at point, and focal length relative to frame width.
- `geometry.py` defines projection, the ridge surface and its breaking jet. `sea.py` turns those surfaces into a clipped painted wave face, turning whitewater, spray and nearer or farther rows of breakers. The falling sheet is tied to the crown of the main wave.
- `beacon.py` draws the rock ledge, tower, balcony and lantern room. `weather.py` projects the cone from the lamp, lights the gusts and builds the ordered two-ink screen. `render.py` sets their overlap and draws the nearby wet rock.
- The final enlargement is nearest-neighbor. Keeping output dimensions at integer multiples of the logical grid preserves the size of the square cells.
