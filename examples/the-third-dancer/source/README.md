# The Third Dancer

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The original drawing is a set of Bézier contours, a posed spatial scene and a procedural studio interior. `the-third-dancer.svg` is the complete editable vector illustration. It contains all its geometry and needs no linked images or fonts.

## Render

Use Node.js 22 or later. The submitted PNG was rendered with Node.js 22.22.3 and `@resvg/resvg-js` 2.6.2, including its matching 2.6.2 native binding. The renderer is the only npm dependency.

From this directory, run:

```sh
npm install
node render.cjs ../final.png
```

To export the parameterized drawing as SVG as well:

```sh
node render.cjs ../final.png --write-svg ../edited-drawing.svg
```

To render edits made directly in the supplied SVG:

```sh
node render.cjs ../final.png --from-svg the-third-dancer.svg
```

## Edit

- `parameters.json` controls the 2560 × 1440 canvas, silhouette and room colors, paper grain, camera, light position and the shared hand target. The title is SVG metadata.
- `geometry.cjs` contains the metre-scale figures and two-link IK. The wall lies at Y = 0, with Z up. The selected camera projects the figures onto a 1200 × 675 drawing grid.
- `contours.cjs` contains the original path plates for the two dancers and the shared shadow. `figures.cjs` binds them to projected joints using `drawing-anchors.json`. Small pose changes follow those joints. A large change to the choreography needs corresponding contour edits.
- `painting.cjs` combines the light-projected outside gestures into the larger wall dancer and joins the two planted-foot casts at the wall. `surfaces.cjs` draws the plaster, barre, shoes, maple boards and deterministic paper tooth.

The supplied SVG groups the performers, wall figure, shadows and room fittings for direct path editing.
