# Cairo

When screen and print output need to share coordinates and stroke rules, you can have the drawing function accept a `cairo.Context`. Use it with an `ImageSurface` for screen output, a `PDFSurface` for print or an `SVGSurface` for single-page vector artwork. Set the unit and scale conventions in the calling code. PDF page dimensions are measured in points.

Define outlines with `move_to`, `line_to`, `curve_to` and `close_path`. To fill and stroke the same path, call `fill_preserve()`, change the stroke source and line width, then call `stroke()`. Calling `fill()` consumes the current path. Enclose local transformations and clipping in `save()` / `restore()`. Saving the graphics state does not save the current path itself.

Use `write_to_png` for a pixel surface and call `finish()` when you are done with a file-backed vector surface. Deliver the source script together with the layout dimensions. Adjusting the original geometric relationships requires reusing those parameters. When diagnosing a stroke, call `stroke_extents()` before `stroke()` and compare the bounds with the page coordinates. If you query after stroking, the path will already be empty.
