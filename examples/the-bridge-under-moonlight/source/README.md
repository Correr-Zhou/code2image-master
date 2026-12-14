# Moon bridge winding

Python 3.12 with the packages in requirements.txt. All coordinates are board coordinates in a 1280 by 720 rectangle. The publication PNG doubles each coordinate dimension to 2560 by 1440.

Install and replay from this directory:

    python -m pip install -r requirements.txt
    python render.py --output bridge.png

**Winding.** The selected picture uses 7,486 fixed pins and 9,135 consecutive spans, returning to pin 0. In winding.json, the index into the pins array is the pin ID, starting at zero. Each pin gives [x,y], with the origin at top left and y increasing downward. Start at sequence[0] and pull one light thread to each successive pin ID. Repeated visits are part of the winding. The file describes every stitch, including connecting and returning spans. Generate the file with `python generate.py --output winding.json` to edit pins or the ordered IDs directly. The renderer uses the saved file when present and reconstructs the default winding in memory otherwise.

**Tools used.** Python and NumPy construct the shared masonry, project visible surfaces and reflect the geometry across the water plane. OpenCV rasterizes the reflected source surfaces into a hidden guide for the horizontal ripple runs and draws each real pin-to-pin span into a local one-channel coverage mask. SciPy computes the nearest-pin links and spanning tree for one uninterrupted thread. Pillow writes the publication PNG. The backing is a seeded dark textile-like field. Its formula takes no scene geometry. All visible elements of the depicted scene come from accumulation of the same light thread.

**Tone.** parameters.json controls the two backing colors, its repeatable grain, the single thread color and its optical density. All colors are RGB from 0 to 255. The render covers each segment separately, so overlap and repeated windings brighten where they fall.

**Geometry edits.** scene.json controls the arch span (half-width), rise, ring depth, the length of either approach and front-to-back bridge depth. The camera lists yaw degrees, eye elevation degrees, base scale, horizontal center and water elevation in board coordinates. bridge.py contains the original parametric stone courses, fixed-seed variations, projected barrel and deck visibility, ripple samples and the linking walk. Surfaces and reflected water share a source geometry. To reconstruct the winding after a geometry edit, run:

    python generate.py --output winding.json
    python render.py --output bridge.png

The same physical thread returns along some ties to move between neighboring motifs.
