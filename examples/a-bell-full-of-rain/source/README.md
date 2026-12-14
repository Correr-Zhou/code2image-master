# A Bell Full of Rain

An original code-drawn oil and impasto painting, 2560 × 1440 px.

## Render

Use CPython 3.12.3. Install the pinned packages in a virtual environment, then run from this directory.

```sh
python -m pip install -r requirements.txt
python -B paint.py --output ../final.png
```

The renderer uses the CPU. It generates the complete image from geometry, pigment fields and seeded brushwork. All color and shape inputs are in the source.

## Edit

- `parameters.json` contains the canvas size, camera eye and target, focal length in canvas-width units, bell-axis tilt, height scale, level of the horizontal water plane in metres, three palette colors, brush scale, relief strength and seed. The camera uses metres and +Z is up. A brush scale of 1 gives the original mark sizes.
- `geometry.py` holds the editable outer and inner bell sections, crown loops, mouldings and wear on the lip. It fits the timber seats to the metal, cuts the pool at the water level and builds the individual foundry structures.
- `pigment.py` computes visible light and shadow, reflected aperture, mineral crusts, wood fibres, wet cobbles and paint directions for each surface.
- `oil.py` lays the paint in three passes and lights its deposited ridges. The final PNG combines the optical and painted layers. Edit a surface in the source and rerender to change it.
- `paint.py` is the entry point. Use `--parameters path/to/settings.json` to render an edited copy of the settings.

The root replay manifest renders `final.png` into its working directory. Run that command from a fresh copy of this source to keep the editable-source directory clean.
