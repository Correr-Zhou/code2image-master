# The Cold Ledger

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The editable artwork is a data-backed horizontal variance bridge. The SVG preserves type, the two pears, the scale, the six numerical spans, row rules, connectors and direct labels as native editable objects.

## Rebuild

Use Node.js with npm. The reference export used Node.js 24.16.0 and @resvg/resvg-js 2.6.2 with its matching Linux x64 GNU binding. The four Liberation faces used for rendering ship with the source; their licence is in type/LICENSE.txt.

```sh
npm ci
node render.cjs
```

This writes final.svg and final.png to the working directory. An optional argument gives another output stem, for example `node render.cjs ./proof`. Run the command from a writable directory and create any parent directories first.

## Edit

- Change the title, period, organisation, budget, actual and ordered driver amounts in accounts.json. Amounts are expressed in thousands of pounds. The render checks that the ordered changes reconcile to the stated actual, then computes the spans, zero crossing, annotation and budget variance.
- Change colours, chart bounds, row spacing or fruit scale in design.json. The published design uses six rows on a 16:9 landscape canvas.
- Edit the paths and cuts of the pear imprint in fruit.cjs. The complete vector composition snapshot, ledger.svg, can also be opened in an SVG editor. The editable text uses the included Liberation Sans and Liberation Serif faces.
