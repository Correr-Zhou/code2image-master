# The Falcon’s Hood

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

An original digital egg-tempera painting, 2560 × 1440. The grouped SVG holds the editable curves, clipped pigment strokes and palette. The Python modules generate those forms from the seated pose, selected camera and color parameters. The final Node pass adds seeded gesso tooth and embeds the title.

## Render

Use Python 3.12.3 and Node.js 22.22.3 with npm 10.9.8, the versions used for the delivered panel. Python uses its standard library. The lockfile pins the JavaScript dependencies, including the platform renderer.

From this directory, run

```sh
npm ci
python3 -B paint.py final.png
```

The render writes `final.png` and regenerates `the-falcons-hood.svg`. You can give `paint.py` a different PNG output path.

## Edit

- Edit the original curves directly in a copy of `the-falcons-hood.svg`. Preserve group order at the fingertips, hood and perch.
- For generative edits, use `parameters.json` for the red-earth, plaster, linen and feather colors, seeded mark pattern, hatch strength and panel tooth. The composition uses a 1200 × 675 drawing grid and a 16:9 export.
- `geometry.py` and `composition.py` define the camera, light rays, arm solves and principal shapes. The workshop, apprentice, falcon and leatherwork each have a drawing module. `finish.py` sets their painting order.

To export a hand-edited SVG with the delivered panel finish, run

```sh
node render.cjs edited.svg edited.png 2560
node finish-panel.cjs edited.png 0.84 17631
```
