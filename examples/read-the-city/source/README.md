# Read the City

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The native drawing is `poster.svg`. Its title, topic and event details are live text. The four routes are stroked circular arcs with straight approaches and exits. The bundled Liberation Sans 2.1.5 Bold and Regular faces reproduce the typography in a vector editor when installed.

## Rerun

Run these commands from this directory in a working copy. Node.js 22.22.3 and @resvg/resvg-js 2.6.2 were used for the release. The package installs the matching native renderer for the host platform.

```sh
npm install --omit=dev
node render.cjs final.png
```

The second command renders the PNG and writes the corresponding editable `poster.svg`. With the prepared workspace dependencies already available, only the second command is needed.

## Edit

Change the copy, weights, tracking, optical shifts, baselines and ink colors in `parameters.json`. Dimensions inside the drawing use a 1280 × 720 viewBox. Each unit occupies two pixels in the 2560 × 1440 export. The route block controls the concentric turn, lane pitch, stroke width and termination. The event rule follows the top edge of the inner lane when those values change.

To render direct edits made in a vector editor, supply the edited SVG as a second argument.

```sh
node render.cjs edited.png poster.svg
```

This mode reads the supplied SVG and preserves its geometry. Both modes load the included font files explicitly. The font license and upstream attribution are in `fonts/LICENSE.txt`. The drawing and renderer use local inputs throughout.
