# The River Remembers the Rain

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

A large fish lowers its barbels into clay-colored runoff. The little fish take the bend beneath it and rise toward the fork of its tail. The artist's portfolio documents *Fish* (2021), an acrylic-on-paper work by contemporary Pardhan Gond painter Japani Shyam. It informed the decision to give the fish a self-contained presence on paper. The silhouettes and the systems of scales, gill marks, rays and sediment strokes in this picture are original. [Japani Shyam, Fish](https://www.artmajeur.com/japani-shyam/en/artworks/15844483/fish)

## Render

The drawing uses the Python standard library. Export uses Node and the platform binary installed by the exactly pinned npm package. The verified environment uses Python 3.12.3, Node 22.22.3 and @resvg/resvg-js 2.6.2. From this directory, run the following commands.

```sh
npm install
python3 -B render.py --output render.png
```

The result is 2560 × 1440. Add `--svg edited.svg` to retain a fresh vector drawing from the same run. The generated `artwork.svg` opens directly in a vector editor and contains all paths, pigment colors and paper texture. Export a manually edited SVG with `node render-svg.cjs edited.svg render.png 2560`.

## Edit

- `parameters.json` holds the palette, seed, camera and main fish position. Keep `mark_spacing` between 0.7 and 1.4 for legible repeated flank marks. A larger value spaces them further apart.
- `geometry.py` holds the body and fin Béziers, channel axis, individual school stations, offsets and lengths. The small fish turn with the stream tangent at their stations.
- `ornament.py` and `marks.py` build the markings in local body and fin coordinates. Each set follows its supporting contour.
- `river.py` draws the first rain, the silt pulse and the broken streamlines around the school. `picture.py` composes those groups with the original fish and paper grain.
