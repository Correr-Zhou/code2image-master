# How a cistern stops filling

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

Use Node.js and npm. The only external runtime dependency is @resvg/resvg-js 2.6.2, which installs a native binary for your operating system and CPU. From this directory, run:

    npm install
    node render.cjs final.png

The command also writes final.svg beside the PNG. Open the SVG in a vector editor to change individual curves, groups, callouts or lettering. To regenerate geometric changes, edit parameters.json and rerun. The two panels use a shared orthographic camera and pivot. Water level and seal contact derive from the float arm angle, so edit these inputs together. The illustration represents a lever-mounted pad over an upward-facing inlet.

The bundled Liberation Serif and Liberation Sans files are loaded directly by resvg. Their license is in fonts/LICENSE.txt.
