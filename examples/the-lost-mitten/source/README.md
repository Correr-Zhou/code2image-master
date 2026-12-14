# The Lost Mitten

The renderer draws the entire 2560 × 1440 paper collage from the paths and procedural paper stocks in this directory. The artwork title is embedded in the PNG metadata.

## Rerun

Use Python 3.12.3 and the exact package versions in requirements.txt. From this directory, run

```sh
python3 -m pip install -r requirements.txt
python3 -B render.py final.png
```

The output argument can be any writable PNG path. The published render uses the supplied parameters without overrides.

## Editing

- In `parameters.json`, change `mitten`, `parka` or `jacket` to a six-digit hex colour to recolour its main sheet. The cut highlights, shade sheets and lining have separate colours in the drawing.
- `paper_grain` scales the stock texture, with 1.0 as drawn. `rain_density` multiplies the number of oblique rain strips on the window. The seed determines paper mottling, fibres and small edge variations.
- `reach_withdrawal` moves the child's palm left in scene units and solves the connected arm. For small pose edits, 9–20 keeps the reach near the original. The published value is 14.
- The camera uses yaw and pitch in degrees, a relative zoom and a three-coordinate target. Composition and hand clearances were drawn for the supplied camera.

`render.py` sets the stacking order. `geometry.py` contains the path sampler, projection and two-link joint construction. `scene.py` supplies shared human anchors, the tiled floor, projected shadows, reflections and the bench. `room.py` draws the street, glass and laundry machines. `people.py` contains the layered figure silhouettes, fingers, fabric and facial details. `lost.py` draws the basket contents, dangling knit and near side of the pinch. `paper.py` synthesizes the paper stock, edge fibres and contact shadows. All editable geometry and materials are native code. The render uses no external images or fonts.
