# After the Factory

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The source is a 1280 × 720 vector composition rendered at 2×. The grouped, editable vector edition is `poster.svg`. Its title uses original glyph paths. The subtitle, date and venue remain live text. For editing them in an SVG editor, install the included Liberation Sans Bold 2.1.5 face.

## Rerun

From this directory, with Node.js 22 and npm installed, run

```sh
npm ci
node render.cjs poster.png
```

The PNG is exactly 2560 × 1440. Supply a second path to write the editable SVG in the same run, e.g. `node render.cjs poster.png poster.svg`.

## Edit

- `parameters.json` controls the copy, palette, headline positions and tracking, cutoff, subtitle, and recording trace. Trace envelope points are normalized horizontal position and relative amplitude. Keep them ordered from 0 to 1.
- `lettering.cjs` contains the original display capitals and optical pair spacing. Add an outline there when changing the headline to use a new character.
- `poster.cjs` builds the five named vector groups and their component shapes. The right edge of the waveform and the left edge of silence share the same cut coordinate.

The render uses Node.js 22.22.3, @resvg/resvg-js 2.6.2 and its matching platform binary. Exact versions and integrity hashes are in `package-lock.json`. The renderer loads the shared font directly. Its license is in `assets/`.
