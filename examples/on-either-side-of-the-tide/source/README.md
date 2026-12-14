# Tide Line

Install Python 3.12 and install the pinned dependency with `python3 -m pip install -r requirements.txt`. In this directory run `python3 tide.py tide.png`. The standard render is 2560 × 1440 RGB. Use `--width 960` for a small proof. Python 3.12.13 and Pillow 11.1.0 were used for publication.

## Edit

`parameters.json` holds the print width, supersampling, phase seed, two color ramps, lattice transform, and tidal boundary. The slope and transition width move the exchange between the active flock and school. Use `--parameters other.json` to compare palettes.

The shared geometry lives at the top of `tide.py`. Two periodic cubic outlines, UA/UB and LA/LB, and two joining edges, BILL and SNOUT, define the complete planar partition. The bird and fish use those same curves in opposite directions. The wing tips also delimit the stem of the neighboring fish. Each instance is translated in a 200 × 105 period before a shared, orientation-preserving tidal bend. Keep mating endpoints aligned when changing the period or junctions. The bird_plates and fish_plates methods draw the individual stencil shapes. All stencils are clipped to the exact scan-converted owning cell.

The scan converter uses closed-left, open-right subpixel intervals. At each subpixel row, the renderer checks for both gaps and double coverage before painting. The twofold supersample is resolved once at the end. The artwork uses no external images, fonts, or network services.
