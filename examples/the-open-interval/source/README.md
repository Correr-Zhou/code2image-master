# The Open Interval

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

This source renders the unlettered artwork at 2560 × 1440. The title is embedded in the PNG metadata and the SVG's title element.

## Render

The production environment used CPython 3.12.3 and Pillow 11.1.0. From a copy of this directory, run

```sh
python3 -m pip install -r requirements.txt
python3 draw.py --output rendered.png
```

To write an editable SVG from the same coordinates as the PNG, run

```sh
python3 draw.py --output rendered.png --svg interval.svg
```

## Edit

Open `the-open-interval.svg` in a vector editor to edit individual planes, bars and junctions. Each rectangle has a name and belongs to a compositional group. Direct edits to this file can be exported from the editor.

For a parameter-driven revision, edit `parameters.json` and rerun the Python drawing. The design space measures 960 × 540 units from the upper-left corner. Both exporters snap shared edges to the same publication pixel.

| Parameter | Effect |
| --- | --- |
| `palette` | Sets the white ground, black divisions, and three primary pigments. |
| `red_right` | Moves the red face's right edge, its jamb and the start of the high horizontal tie together. |
| `entry_height` | Sets the white interval between the short tongue and the upper edge of the blue bank's rail. |
| `yellow_left` | Moves the right-hand yellow plane, upright, and overhanging sill together. |
| `yellow_base` | Sets the underside of the yellow sill. The yellow plane and its cap follow. |
| `floor_end` | Sets the free end of the long rail under blue, changing its overlap with yellow. |

The complete rectangle construction and remaining proportions are in `compose()` in `draw.py`. The artwork uses solid fills and needs no external images or fonts.
