# The Shadow of the Stair

The original is a procedural pen-and-watercolour drawing. Run these commands from this directory with Python 3.12 (authored using 3.12.3).

```sh
python -m pip install -r requirements.txt
python render.py --output final.png
```

The resulting RGB PNG is 2560 × 1440. It carries the artwork title in its PNG metadata. The default render is deterministic and uses only the source files here.

## Editing

- `parameters.json` sets the palette, paper seed, spatial dimensions, sun direction, blossom density and framing. The camera array gives azimuth and elevation in degrees, horizontal span in metres, then the three coordinates of its target.
- `geometry.py` contains the native stair and rail geometry, the projection of sunlight onto wall and paving, and the limb construction. The rear wall is at y = 0, the floor at z = 0, and increasing y comes out into the court.
- `courtyard.py` draws the masonry, joinery, paving and ironwork. `garden.py` draws the flowering stems and individual fallen bracts. `caretaker.py` describes the figure, clothing, grips and the bent broom twigs.
- `paint.py` implements the brush, variable pen, paper tooth and diffusion of two wet pigment deposits. `render.py` assembles the painting in depth order and adds reflections and the paper reserve. Translucent washes interact with the underlying painting during rendering.

Use `--parameters other.json` to render with another parameter set. Integer seed and original dimensions reproduce the supplied version.
