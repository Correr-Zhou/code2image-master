# POV-Ray

To cut a hole in a solid with a cylinder of specified dimensions or repeat the same component with a macro, you can use `#declare` in the .pov file to set the radius and depth. In `difference { ... }`, list the base solid first, followed by the solids to subtract. Use `union` to combine objects and `intersection` to retain their shared volume. Extend the cutting solid slightly beyond the target’s outer surface to avoid unstable intersections where two end faces coincide exactly.

Then add a `camera`, a `light_source` and a `texture`, with the color in `pigment` and the surface response in `finish`. Set the image dimensions, antialiasing and PNG format in the .ini file. You can select PNG on the command line with `+FN`. Deliver the .pov and .inc files, texture assets and .ini file for downstream use. The 2D image does not retain the sequence of Boolean operations or the macro parameters used to construct the solid.

If an entire part disappears, first check the order of the base object and the subsequent objects in `difference`. Use `#debug` and `str(...)` to print the cutting solid’s endpoints and diameter. Check the include paths reported by the parser and the camera direction. Then use the parsing log or render statistics to check whether the scene contains the expected objects.
