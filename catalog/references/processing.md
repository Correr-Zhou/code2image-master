# Processing

When you need to arrange geometry frame by frame and want to use Java libraries or an existing .pde sketch, specify `size` and `pixelDensity` in `settings()`. In `setup()`, load the `data/` assets and set `randomSeed` and `noiseSeed`. Use `draw()` to update the state, and define outlines with `beginShape()`, `vertex()` and `endShape(CLOSE)`. For a static work, you can stop with `noLoop()` after the calculation is complete.

After drawing the desired frame, call `saveFrame("frames/####.png")`. The hash marks stand for the frame number. If the work must retain 2D vectors, wrap that frame’s supported drawing commands in the PDF library’s `beginRecord` / `endRecord` calls. Deliver the .pde sketch, data files, renderer and target frame so the geometry and animation can be recalculated.

On high-density displays, the logical `width` and `height` differ from `pixelWidth` and `pixelHeight`. Before exporting, print both sets of dimensions and `frameCount`, and check the frame number in the filename. For a simulation that advances step by step from the first frame, you should also keep the initial state and step size.
