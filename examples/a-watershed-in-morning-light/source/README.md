# The Serein watershed

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Create a virtual environment with Python 3.12 (the published render used 3.12.13). Install the pinned packages, then run these commands from this directory.

```sh
python3 -m pip install -r requirements.txt
python3 plate.py --out relief.png
```

The default image is a native 2560 × 1440 RGB PNG. The four bundled Liberation typefaces are licensed in type/LICENCE.txt.

## Editing the plate

- parameters.json controls the terrain seed, sun azimuth/altitude, hypsometric inks, contour interval, projected ground span, camera direction, DEM sampling and raster scale.
- terrain.py contains three editable channel splines, their downhill grades and glacial valley construction. The two ice bodies have their own bedrock troughs and tapered ice thickness. Nearby flanks are incised along local downhill vectors. The same DEM supplies the surface normals, ray-tested sunlight, view visibility, stream positions, profile elevations and summit heights.
- plate.py draws the water lines and applies visibility against the terrain. It also sets labels, place names, atlas layout, symbols, distance scale and profile. The camera uses ground-plane rectification. Its two shears move each mapped surface point by height; [0, 0] gives true plan.
- For a faster edit preview, use `python3 plate.py --res 1000 --scale 0.85 --out preview.png`. Restore the defaults for publication.
