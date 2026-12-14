# Luxor.jl

When you already have Julia arrays, geometry functions, or layout calculations, use `Drawing(w,h,"sheet.svg")` to select the output surface and `origin()` to move the coordinate origin to the center. Store points with `Point` and draw a closed polyline with `poly(points, :stroke, close=true)`. You can also construct the current path with `move`, `line`, and `curve`. Use `@layer begin … end` to restore the previous translation, rotation, and styling when the block ends.

To fill a path and then stroke the same path, use `fillpreserve()` to keep it, change the color, and call `strokepath()`. Finish the file with `finish()`. You can request a different surface by changing the target extension to .pdf or .png. Keep the .jl file, point arrays, and Julia dependency information. The outlines in the SVG can be edited further.

If mathematical data plots correctly from left to right but is inverted vertically, first print the results of mapping two known points into drawing coordinates. `origin()` only translates the origin. Positive y still points downward in the drawing area. If you need Cartesian coordinates, convert y explicitly and decide whether the transform should also flip the text.
