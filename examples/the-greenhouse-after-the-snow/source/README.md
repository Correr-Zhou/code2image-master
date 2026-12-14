# The Greenhouse After the Snow
Original code-drawn wax-crayon illustration. It runs offline using Python 3.12.13 with NumPy 1.26.4 and Pillow 11.1.0. Install the pinned packages from requirements.txt in your Python environment, then run from this directory:

```sh
OPENBLAS_NUM_THREADS=1 python -B render.py --output render.png
```

The default size is 2560 × 1440. Edit parameters.json to change width, camera, wax seed or finish. The height follows the 16:9 frame. scene.py defines the shared greenhouse geometry, rafters, open bay, sun vector and cameras. greenhouse.py projects the world, resolves painted overlaps and clips the light to the receiving surfaces. opening.py draws the exposed glazing rebate and snowy edges. light.py clips camera rays to the light passing through that bay. painting.py draws the snow relief, boards, nursery pots and leaves. wax.py builds directional pressure marks against a fixed paper relief. All distances in the 3D scene use metres.
