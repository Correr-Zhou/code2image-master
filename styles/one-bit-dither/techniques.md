# Drawing techniques for 1-bit dithering

## Design the color shapes before assigning pixels

Draw the subject’s silhouette in two colors and mark the areas that need midtones. For a regular pattern, you can use a threshold matrix that gives progressively greater coverage. Compare the brightness in each area with the matrix thresholds, keeping the phase consistent throughout. The proportion of black pixels determines the value of each plane. Leave a buffer of solid color at contact edges and near small type. Restarting the pattern at the top left of every object tends to produce an unintended stripe at a seam.

## Decide how far the error can travel

For a more continuous tonal transition, you can quantize each pixel to one of the two colors in scan order and distribute the brightness error to neighboring pixels that have yet to be processed. If you reverse the scan on alternate rows, mirror the distribution direction as well. This can reduce streaks running in the same direction. Stop propagation in areas reserved for letterforms or hard contours, and redraw narrow edges at a deliberately chosen coverage. Dense, short, wormlike marks in a solid shadow often mean that an input value that should be constant is still fluctuating.

## Look for problems at two scales

At the logical resolution, check that the image contains only two colors. Then view it at an integer multiple using nearest-neighbor scaling, and compare the apparent values of the shadows from a distance to check their light-to-dark order. If you can see the dots but the form lacks volume, increase the difference in coverage between planes or merge intermediate levels. A third color along a stepped edge usually comes from antialiasing or a final resize. Go back to the binary canvas to export.
