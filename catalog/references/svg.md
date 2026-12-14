# SVG module

Declare the SVG’s width, height, `viewBox` and `image/svg+xml` output. Keep the native file with any raster delivery. Use paths, groups and clipping to preserve editable geometry and check how dimensions and alpha affect composition. [Official SVG 2 specification](https://www.w3.org/TR/SVG2/)

## Preserving local edits in paths

Group outer contours, hatching and annotations separately. Retain paths or the parameters that generate them when individual marks need to be adjusted. Use native `<text>` when the wording must remain editable, and declare the fonts that the layout requires. Once text is converted to paths, edits apply to the glyph outlines.

- *Spring Beneath the Bridge* retains the bridge and swallows as editable paths with grouped pen marks. [Editable SVG export](../../examples/spring-beneath-the-bridge/README.md#editable-svg--可编辑-svg) · [Artwork record](../../examples/spring-beneath-the-bridge/evidence.json)
- *The Sail Comes Down* keeps its hull, sail, crew, rigging and directional cut marks in named groups. Source parameters control the sail’s wind pressure and the pattern of cuts in the water. [Editable source guide](../../examples/the-sail-comes-down/source/README.md) · [Artwork record](../../examples/the-sail-comes-down/evidence.json)
- *Read the City* declares the same coordinate grid for the live text and the four parallel route bands, with the required font faces bundled. [Editable source guide](../../examples/read-the-city/source/README.md) · [Artwork record](../../examples/read-the-city/evidence.json)
