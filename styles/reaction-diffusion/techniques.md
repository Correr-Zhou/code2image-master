# Drawing techniques for reaction-diffusion patterns

## Let the initial conditions determine where growth begins

For a Gray–Scott model, set up two grids of equal size, U and V. In the background, set U close to 1 and V close to 0. Place small patches of V in selected areas and lower U locally. At each step, use the old grids to compute dU = Du·∇²U − UV² + F·(1−U) and dV = Dv·∇²V + UV² − (F+k)·V simultaneously, then update both fields with the same time step. Use a discrete Laplacian with an explicitly defined scale. If values immediately spike or a checkerboard pattern appears, first reduce the step size and check the boundaries and the read and write buffers. Clamping the values will mask errors.

## Choose the pattern structure with small, reproducible trials

Keep the grid, diffusion coefficients, seed, and boundary conditions fixed. In the study, vary only the feed rate F, the removal rate k, or the time at which you take a snapshot. Watch whether the spots divide, elongate, or fade. Use periodic boundary conditions when the edges need to join seamlessly. To make a locally active region, you can confine the initial seeds or vary the parameters gradually. If a hard mask cuts off the entire field, decide whether the pattern should close at the edge or continue beyond the frame.

## Define the output scale

Map V or the difference between the two fields to a continuous tonal scale or a set of contour lines. Check whether small branches remain distinct at the intended size. If the pattern is too fine, first change the physical extent represented by the computational grid or the extent of the crop, then adjust the colors. If an unintended rectangular seam appears, check the periodic boundaries and the consistency of the color mapping across the join.
