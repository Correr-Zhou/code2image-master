# drawsvg

If your program already has control points and you need to change curves or masks repeatedly, you can use `import drawsvg as draw` with v2. Create the drawing with `draw.Drawing(w,h)` and a path with `draw.Path(fill=..., stroke=...)`. Call `M`, `L`, `C` or `Z` in succession on the path, then use `drawing.append(path)` to add it to the document. Use `draw.Group` to organize local transformations and `draw.ClipPath` to manage clipping outlines together.

With `save_svg(...)` you can deliver structured SVG directly. The `save_png(...)` method requires additional rasterization support. Keep the Python control points and generation rules. Paths remain editable in the SVG. If only pixels are needed downstream, you can convert the SVG separately and record the conversion dimensions.

By default, v2 follows the SVG convention in which the positive y-axis points down. When migrating older `drawSvg` scripts, check the import name and coordinate conventions. Read the root SVG `viewBox` and the `d` attribute of the first path. Use a pair of known endpoints to verify the vertical positions, paying particular attention to older data with the origin at the center.
