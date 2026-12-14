# Night Garden

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

An original two-ink poster. Vermilion carries the flowers and their pollen. Indigo carries the moths, flight paths, moon and lettering. The dark feeding marks are the product of both ink densities on the same paper.

## Rerun

Use Node.js 22.22.3. Copy this directory to a fresh working directory, enter the copy, and run:

```sh
npm ci
node print.mjs night-garden.png
```

The output is a 2560 × 1440 RGB PNG. The locked dependencies are resvg-js 2.6.2 and pngjs 7.0.0. The renderer reads the two SVG separations and the included DejaVu Sans font, then applies the seeded paper and ink texture.

## Edit

- **Vector separations.** Open `garden.svg` and `visitors.svg` in a vector editor. Black is full ink coverage and white reserves the paper. Run the print command to combine your edited separations.
- **Print settings.** In `parameters.json`, change the paper or ink RGB values, texture strength, random seed, or indigo plate offset. The offset uses the 1280 × 720 drawing grid.
- **Rebuild the geometry.** Edit the paths in `botany.mjs` and `visitors.mjs`, or adjust the type boxes and the subject transforms in `parameters.json`. Each subject transform is [x, y, rotation in degrees, scale]. Run `node compose.mjs` to regenerate both SVGs, then run the print command. Regeneration replaces both SVG files.
- **Lettering.** The title uses an original path alphabet in `lettering.mjs`. The two smaller lines remain editable SVG text. The artwork page links to their font, and its license is included.

The two shapes that meet at the flower share local attachment points for the feeding tube and pollen filaments. The print renderer multiplies the independently measured ink transmissions at each pixel.
