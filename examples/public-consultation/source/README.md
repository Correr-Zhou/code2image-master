# Public Consultation

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

The native publication master is artwork.svg. Its groups retain the chamber, portrait, mahogany dais, brass suggestion box, glass conduit and individual letters as editable vector geometry. The title lives in SVG metadata. The picture carries no lettering.

With Node.js 18 or later, run `npm install` once and `node render.cjs` from this directory to produce render.png at 2560 × 1440. The renderer reads the edited SVG directly.

For geometric changes, edit parameters.json or scene.py and run `python3 generate.py` to regenerate artwork.svg before rasterizing. Python uses only the standard library. portraitScale scales the sitter about the seated portrait anchor. smileWidth scales the smile horizontally about its center, with 1.0 the extended ceremonial grin and 0.75 a quieter expression. outletX moves the bend and bin together in world space. Other controls adjust ink, coat, timber and grain. View A is the selected publication camera. Regeneration replaces manual changes made directly in artwork.svg.
