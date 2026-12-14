# Techniques for generative flow-field art

## Build a field that produces the intended drawing

Define a vector that varies with position. You can combine an overall direction with a local rotational field and low-frequency perturbations. Keep some areas where the main flow is clear, and concentrate changes of direction near the intended turns. First display a sparse set of arrows or trace lines from just a few seeds to check where the main flow rounds an obstacle or swirls back on itself. If angles jump randomly throughout the image, increase the spatial scale of variation in the field before adding more curves.

## Resample along the path to avoid carrying the initial seed direction through every step

Advance from each seed in small steps. Take fresh direction samples at the current position and the predicted half-step position, and use the midpoint direction to locate the next point. Normalize the vectors when you need equal arc-length sampling, and stop in regions of zero speed. A path can stop when it crosses the boundary, hits an obstacle, or approaches an existing trajectory. Construct layers that allow intentional crossings separately. An excessively large step can skip over a vortex center or cut through a bundle of lines that should run parallel.

## Shape the flow with spacing

Record existing line segments in a spatial grid. Use distance to decide whether to place a seed or when to stop a line, leaving open space on the outside of turns. At a small size, look for a main bundle of flow lines and gaps the eye can follow. Look closely at sharp turns for neighboring paths that cross repeatedly. If all areas are equally dense and black, place fewer seeds or widen an important gap. Lowering the opacity of individual lines only turns the congestion gray.
