# svgwrite

To take existing Python point sets or layout data into a vector editor, first create `svgwrite.Drawing(filename, size=(w,h), profile='full')` and set the logical coordinates with `dwg.viewbox(0,0,w,h)`. Create a group with `dwg.g(id=...)` and elements with `dwg.path(d=...)` and `dwg.text(...)`. Use `add` to attach the elements to the group and then the group to the root. Creating a child element alone does not attach it to the document.

Put gradients and markers in `dwg.defs` and reference the same IDs in the shape attributes. Use `dwg.save()` to write a file or `dwg.tostring()` to pass the SVG downstream. Deliver the SVG and the Python data source. A separate SVG renderer can produce pixel previews for print or the web. The upstream project is in maintenance mode, so you should record the dependency version with the generating script.

Use an XML parser to count `path` and `text` elements in the SVG namespace and check the group hierarchy. If an attribute raises an error during construction, first check the allowed attributes and their names for the relevant SVG profile. For example, the Python parameter `stroke_width` maps to the SVG attribute `stroke-width`.
