# SVG.js

When the deliverable needs to retain the ID, group and path of each mark, create the root element with `SVG().addTo(host).size(w,h).viewbox(0,0,w,h)`. Use `draw.group()` to manage coordinate systems and `group.path(d)` or `group.text(...)` to add content. Put repeated components in `defs` or `symbol` and reference them with `use`. Editing one definition updates multiple instances.

In SVG.js 3.2, `draw.svg()` exports the root element and its descendants. Use `draw.svg(false)` when you need only a fragment containing the child elements. Keep the original SVG, the generating script and any external fonts or images. When the file must be self-contained for exchange, include the styles and resources it depends on in the document. Use a separate SVG renderer for the raster preview.

When combining symbols from several documents, duplicate `id` values can make gradients, masks or `use` references point to the wrong object. Use XML/DOM tools to count duplicate IDs, resolve each `href="#…"` and `url(#…)` target, and check the dimensions and aspect ratio of the root `viewBox`.
