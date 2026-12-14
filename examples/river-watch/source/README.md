# RIVER WATCH

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

An editable vector dashboard for the fictional 18 October exercise. Open `river-watch.svg` in a vector editor to edit its named groups, paths, fills and live text. Install the bundled Liberation fonts for matching type in your editor.

## Rebuild

Use Node.js 22.22.3 and npm. In a copy of this directory, run

```sh
npm ci
node render.cjs final.png
```

The renderer writes a 2560 × 1440 PNG. To also regenerate the editable SVG, run `node render.cjs final.png river-watch.svg`. Both output paths are relative to the current directory. An existing path is overwritten. The source uses the bundled TTFs directly and loads system fonts only in an external vector editor.

## Edit

- `parameters.json` contains the two original data series, station names, alert heights, start hour, hourly interval, title, exercise designation, date, palette and canvas dimensions.
- `layout.cjs` maps stage and local time into the shared coordinate system. The composition is set for these two twelve-reading series on a 1280 × 720 logical artboard at 2× export scale.
- `render.cjs` draws the masthead, chart and annotations, duration tracks and observation log. `river.cjs` generates the original decorative bank contours. `graphics.cjs` contains data calculations, SVG primitives and raster export.
- `package-lock.json` pins resvg-js 2.6.2 and its platform binaries. The font files are Liberation Sans Regular and Bold and Liberation Mono Regular, version 2.1.5, under the included SIL Open Font License.

## Reading the figures

The crest is the highest hourly observation at each station. The lag is the difference between those observation times. The chart connects successive samples with straight lines. For each segment crossing its station's alert line, the crossing fraction is `(alert - startStage) / (endStage - startStage)`. The duration is the sum of portions strictly above the threshold, clipped to the observation window. Clock labels and elapsed durations are rounded independently to the nearest minute.
