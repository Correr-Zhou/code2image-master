# The last wet margin

A wordless, original code-drawn view of a retreating salt pan. The warm outer islands and connected blue-green growth are different regimes of the same deterministic reaction–diffusion calculation.

## Render

Tested on Linux x86-64 with CPython 3.12.3 and GCC 13.3.0. A C99 compiler invoked as `cc` builds the two-buffer solver in a temporary directory. The Python dependencies and exact versions are in `requirements.txt`.

```sh
python3 -m pip install -r requirements.txt
python3 draw.py --output final.png
```

This command runs the simulation from the initial seeds. To save the terminal arrays, run `python3 draw.py --field terminal-field.npz --output final.png`. To repaint from those arrays without repeating the simulation, run `python3 draw.py --from-field terminal-field.npz --output repaint.png`.

## Edit the image

- `parameters.json` defines the canvas, simulation grid, random seeds, iterations, diffusion coefficients, time step, feed and removal rates, and the principal mineral and brine colors.
- `draw.py` defines the two banks and dry seed families in normalized pan coordinates. Change the bed and wet belt in `domain` and `run_field` to reorganize the composition. The map used to grow the islands also contributes to the color of the exposed shelves. Changing either the domain or chemical parameters requires a new full simulation.
- `gray_scott.c` implements the numerical step. `surface.py` paints gypsum terraces, clustered dry efflorescence, brine strata and a broken fine salt crust from the computed concentrations and shared basin coordinates.
- `terminal-field.npz` contains editable float32 planes `U`, `V` and dimensionless `domain` in image row order. U and V are the two terminal concentrations. The domain stores the position relative to the wet basin. For color/material changes, edit the palette or painter and render directly from these arrays.

The final frame uses a 1280 × 720 grid evolved for 960 explicit Euler steps at dt = 1.0, with Du = 0.19 and Dv = 0.085. The five-point finite-difference Laplacian has unit grid spacing and reflecting (zero normal flux) boundaries. Updates use the previous values of both fields. Feed/removal vary smoothly from 0.033/0.064 over the dry pan to 0.030/0.0573 along the active northern margin. On the exposed pan, a local substrate variation modulates the nominal removal rate by up to 0.0044. Outside the established bank, mineral slivers nucleate at steps 580, 710, 811, 887 or 936, producing deposits of unequal ages. These times and the dry seed are editable in the parameter file. The initial U/V levels and spatial weighting are in the source. The 2560 × 1440 paint pass samples those concentrations and calculates the mineral surface at output resolution.
