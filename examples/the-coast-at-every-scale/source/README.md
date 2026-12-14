# Returning coast

Render the coastal relief from its editable plane outlines, basin transform tree and shared height field. The default export is a 2560 × 1440 RGB PNG.

```sh
python -m pip install -r requirements.txt
python render.py --output coast.png
```

Run both commands in the source directory. The tested interpreter is CPython 3.12.13. Pass `--params alternate.json` to use a copy of the parameter file.

## Editing

- `coastline` contains world-space knots around the mainland and its recurved capes. A periodic cubic passes through them, then seeded recursive displacement breaks each segment into smaller rocky sections. The displacement falls at each generation and stops at the model’s sub-unit spacing.
- `pool_profile` contains the small return in normalized coordinates. In `basin_families`, each root is [x, y, horizontal radius, vertical radius, rotation in degrees]. Child transforms give an offset in the parent’s normalized axes, scale ratios and relative angle. Each child becomes the parent for its descendants.
- `low_shelves` lowers cliff height around sheltered intertidal platforms. `pool_areas` locates the shallow-water tint. Keep these coordinates with a moved basin.
- `camera` sets the view center, azimuth, elevation and world span. `bedding_scale` controls stratum frequency. The named RGB arrays edit the main materials. `world_step` is the sampling interval of the common terrain.
- Set `seed` to vary fine rock edges and weathering. Primary capes stay tied to their authored knots. The sea is a level plane and the camera selects the nearest intersection with the terrain. Directional light and cast shadows are calculated on that terrain.

The script uses no external image, font, network resource or system path.
