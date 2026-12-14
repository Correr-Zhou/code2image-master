# Latchwater Municipal Rail · Night rail

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

A fictional late-night rail schematic. The map has four bidirectional services. K and T both serve West Lock and East Lock and share the short segment between them. The two dots on each lock symbol mark the stopping lines and show that riders can change between them. The four single-ring interchanges connect their intersecting services.

## Rerun

Use Node.js 24.16.0 and npm. From this directory, install the declared renderer once and run the two-file export.

```sh
npm install
node render.cjs output.png map.svg
```

The PNG is 2560 × 1440. The second argument is optional and writes an editable SVG with station and line IDs and live text. The export uses SVG geometry and the bundled Liberation font files with system font loading disabled. Install or activate the font files listed on the artwork page when editing the SVG in a vector editor.

## Edit the map

- In `network.json`, each station ID has a name, a coordinate in the 1600 × 900 design frame, and a three-part label offset (horizontal distance, vertical distance, anchor).
- Each line owns an ordered `stops` array, a color, stroke width and one SVG control sequence in `legs` for each neighboring stop pair. The last H, V, L or Q in a sequence takes its endpoint from the destination station. Keep both coordinates and bend controls in view when moving a station. Shared station IDs determine transfers; end stops determine the terminus badges.
- `sharedCrossing` identifies its pair of stopping points and the offset service through the span. `journey` supplies the initial station and the destination of each leg. The renderer checks that each leg serves both of its endpoints.
- `masthead`, `shores`, `palette` and `canvas` carry the main text, map colors and output dimensions. The two shore contours and geographic details live in `shore.cjs`. The font sizes, key, symbols and page layout are in `render.cjs`.
- `package.json` pins @resvg/resvg-js to 2.6.2. Its matching native binary is selected by npm for the host platform. The font license is in `fonts/`. Exact file hashes are in the artwork record.
