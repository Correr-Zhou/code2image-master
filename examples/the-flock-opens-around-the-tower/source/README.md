# Evening flock

From this directory, install the pinned Python packages and run the renderer.

```sh
python3 -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python3 render.py --output final.png
```

The native renderer was verified with CPython 3.12.13. The default canvas is 2560 × 1440. Use `--width 960` for an inexpensive preview. All scene geometry, bird silhouettes, sky fields and roof shapes are generated in these files.

`settings.json` holds the seed, integration step and selected time, particle count, perception and separation radii in metres, camera, architecture/flight obstacle and composition. The coordinate system uses metres with +Y upward. The tower and its avoidance envelope share the obstacle center, half-width, dial elevation and finial height. Camera parameters are in the CAMERAS table in `render.py`. The ground skyline and sky use separate deterministic random streams. The evening light on the masonry depends on each visible wall normal.

`flight.py` advances the flock from loose packets. Each bird steers with its nearest visible neighbors' velocity, cohesion and short-range repulsion, while following a shared migration direction which forks near the obstacle. A radial clearance response steers birds away from the physical tower envelope below the tip. The renderer orients each bird along its projected velocity, varies wing phase and scale, and samples recent positions for occasional short trajectory marks. Changing the seed or time regenerates the flight.

The published frame follows 3,400 birds from seed 831405 for 15.8 seconds, using a 0.2-second step. The clock face sits at 22.5 m and the tower finial at 29.7 m. The selected `far` camera looks diagonally towards both lit dials. In the later `reunion` composition, the flock's downstream speed falls locally around x = 21 m, producing the dark gathering at the meeting of the two streams. `evening.py` controls the settlement and lit cloud edges.
