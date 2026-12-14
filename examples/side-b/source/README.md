# SIDE B

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The final poster is 2560 × 1440 pixels. The drawing uses a 1280 × 720 design coordinate system. `poster.svg` is a complete editable vector original. The headline is original path lettering, and the two event lines are live text in the supplied DejaVu Sans face.

## Render

Use Node.js and run these commands from this folder in a working copy.

```sh
npm install
node render.cjs --out rendered.png
```

The render uses `@resvg/resvg-js` **2.6.2**. Its platform-specific native dependency is pinned to the same release by that package. The verified environment used Node.js **22.22.3**, Linux x64 glibc and `@resvg/resvg-js-linux-x64-gnu` **2.6.2**. A prepared installation containing those dependencies can run the second command directly. The renderer loads only the supplied font.

## Edit

- Edit `parameters.json` to change the ink colors, event copy, title spacing, impression angles, record position and radius, checker size or signal weight. The headline uses the drawn S, I, D, E and B glyphs. Its last word is placed inside the label.
- Edit `draw.cjs` to reshape the letterforms, groove arcs and rhythm trace. The impressions share a pivot. The label and outgoing beat follow the record.
- After a parameter or code edit, run `node render.cjs --svg poster.svg --out rendered.png` to regenerate both formats.
- For direct vector editing, open `poster.svg` and install the supplied font for live-text display in your editor. Render your edited SVG with `node render.cjs --input-svg poster.svg --out rendered.png`.

The typeface, license and font provenance are in `assets/`. The drawing contains no linked images.
