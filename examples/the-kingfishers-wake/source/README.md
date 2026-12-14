# The Kingfisher’s Wake

The original drawing is Python geometry and a procedural raster painting. Its only input file is [parameters.json](parameters.json). The renderer draws the flax weave, the stitched bird, fish, drops and ripples from their geometry. The PNG title is stored in metadata.

## Rerun

From this directory, with Python 3.12 (verified with 3.12.3), run

```sh
python -m pip install -r requirements.txt
python render.py --output final.png
```

The default parameters render a 2560 × 1440 RGB PNG. All drawing inputs are local. The native stitch rasterizer compiles in memory on first use.

## Edit the drawing

- In [parameters.json](parameters.json), `linen` sets the ground dye. `floss_spacing` sets both the distance between rows and the thickness of a laid strand. Try 0.85–1.2 for finer or coarser work. `floss_lustre` controls the light reflected by the strand ridges. The seed controls the weave irregularities and small differences between stitches.
- `water_center` positions the impact point in the scene. `water_spread` scales the distances between wavefronts. The camera shares its projection between the bird and the water.
- [geometry.py](geometry.py) holds the Bézier shapes, the wing roots and tips, two sides of each feather, the depth fields and the banked wing projection. The nominal drawing width is 1000 units. [design.py](design.py) develops the small feathers, throat, eye stripe, toes, fish fins and split bill. The ordered part list determines interleaving.
- [render.py](render.py) lays the stitches over each shape. Each wing vane has its own set of sloping strands. The fish uses crosswise satin stitches and the water uses short running stitches with scattered ties. [textile.py](textile.py) computes the over-under weave and shades the rounded, twisting floss against an upper-left light.
