# Techniques for fractal graphics

## The rules determine the density of geometric recursion

For one unit, define the scaling, rotation, and translation of its child units. Draw only two or three generations at first. Inspect the holes and passages left between parent and child shapes. If the children merge into a single mass, adjust their scale or relative positions. Random color changes cannot open a solid shape. Stop subdividing according to the projected size of the children. When they fall below a discernible pixel size, composite them according to their pixel coverage to keep fine lines from flickering into gray dots.

## Frame an iterated fractal to compose the image

For a Mandelbrot-type boundary, you can take each pixel's complex parameter c, start at z=0, iterate z←z²+c, and record when the orbit crosses the escape radius. For a Julia-type boundary, hold c fixed and use the pixel position as the initial value. Reaching the iteration limit means only that the point has not escaped within that budget. Start with a coarse computation of the full view to select the boundaries and quiet areas. Zoom in and recompute, increasing the iteration count and supersampling where the boundary needs it. Continuous coloring can soften the repeated bands of equal width in the exterior.

## Check scale and the visual center of gravity

The overall form should read first in a thumbnail. At normal size, the reader should then discover echoes at different scales. If close inspection reveals endless detail but the distant view looks like a sheet of texture, change the viewing window, adjust the arrangement of child units, or keep some areas solid. Record the chosen window, transformations, and iteration conditions so you can return to the same structure when revising.
