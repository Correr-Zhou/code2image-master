# The Field Before Snow

A deterministic colour lithograph drawn in Python. The published impression is a 2560 × 1440 RGB PNG. Each horse, stone, plant, cloud bank and letter is built from the included geometry and drawing code.

## Rerun

Use CPython 3.12.3. From this directory, install the two pinned packages and render to the parent directory.

```sh
python -m pip install -r requirements.txt
python -B render.py ../final.png
```

The positional argument sets the output path. Pass `--parameters path/to/settings.json` to use a copy of the supplied parameters.

## Edit

- `parameters.json` holds the camera, per-horse ground position, heading, size and neck extension, three coat inks, paper colour, snow curtain strength, grass density, crayon tooth and reproducible seed. The camera tuple uses azimuth in degrees, eye height, distance to the target in plan, target height, horizontal field of view in degrees and target x. Scene lengths use metres. Heading follows the x axis toward positive y.
- `geometry.py` holds the shared camera projection, local horse curves, joint chains and wall runs. `horses.py` draws the coats, manes, faces and hoof contacts. `stone.py` lays the individual courses, through stones and terminal coping. The near terminal and reaching horse share the ground and camera geometry.
- `moor.py` draws the weather, fell contours, grazed ground, heather and sedges. `plate.py` supplies the variable-width crayon strokes and seeded noise fields. `render.py` assembles those drawings and transfers them to the paper. The title uses original pencil strokes in `lettering.py`. Add glyphs there for other words.

The published defaults use one unit of grass density and tooth. Keeping the seed fixed holds the natural variation while changing the palette or weather. Moving the reaching horse or wall independently warrants another look at the neck and stone overlap.
