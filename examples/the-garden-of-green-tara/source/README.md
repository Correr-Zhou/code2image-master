# The Garden of Green Tara

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

An original code-drawn painting study on a 2560 × 1440 landscape field. The model for the dark green figure, generosity gesture, flower at the heart, red garments and gold ornaments is the Tibetan Green Tara cataloged as Himalayan Art Resources item 26. The pendant right leg rests on its own lotus. The mountain garden, lotus pool and cloud arrangements were composed for this painting. The title is stored in SVG metadata.

- [Himalayan Art Resources, Green Tara, Tibet, 15th century, item 26](https://www.himalayanart.org/items/26)
- [Rubin Museum, Green Tara, pendant leg and supporting flower](https://rubinmuseum.org/collection/c2005-16-45/)

## Render

Run these commands from this directory with Python 3 and Node.js installed.

```sh
npm install
python3 -B render.py rendered.png
```

The renderer rebuilds `painting.svg` and writes the requested PNG. It uses the Python standard library, `@resvg/resvg-js` 2.6.2 and `pngjs` 7.0.0. The platform-specific resvg binary is supplied by the npm package. The verified environment used Python 3.12.3 and Node.js 22.22.3 on x86-64 Linux with glibc.

## Edit

Open `painting.svg` for direct path, color, gradient and layer edits. To preserve those hand edits in a PNG with the same painted-cloth finish, run the following command.

```sh
node render.cjs rendered.png
```

For a procedural edit, change `parameters.json` and rerun `render.py`. The `palette` entries set the sky, pond, skin, red silk and gold colors. The `surfaceSeed` controls the deterministic pigment and thread variation. A `clothStrength` of 0 removes the cloth modulation and 1 gives the full-strength surface. The delivered setting is 0.78.

`construction.py` preserves the figure's orthographic view and joint solves. `figure.py` builds the continuous anatomy and contact outlines. `treasury.py` paints the figure, jewelry, halos, silk and lotus thrones. `landscape.py` and `garden.py` draw the mountains, clouds, water, plants and birds. `paint.py` assembles the vector drawing. `render.cjs` rasterizes it and applies seeded pigment variation and the cloth weave at final pixel scale. The editable SVG stores the vector paint. The PNG includes the cloth finish.
