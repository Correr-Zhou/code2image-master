# NumPy module

Use a local `np.random.default_rng(seed)` and explicit array shapes and dtypes for operations such as generating paper grain or calculating pigment density. Keep the seed in the editable parameters. Clip floating-point values to the output range before casting to `uint8` to prevent wraparound. Match the recorded library version when comparing output. Pass the RGB or RGBA array to an image encoder. [Official NumPy 1.26 Generator documentation](https://numpy.org/doc/1.26/reference/random/generator.html)

## Constraining numerical fields to object boundaries

A numerical field describes pigment density, lighting or paper grain at each pixel. Multiply the floating-point field by the object’s mask. To apply a grayscale field to an RGB image pixel by pixel, add a trailing axis to give the field the shape `(height, width, 1)`. Keep the seed, coordinate system and resolution together for each object so you can isolate changes to color or pigment concentration.

- *The Rice Fields Hold the Sky* uses NumPy to compose transparent pigment fields, terrace reflections and ripples. [Pigment source](../../examples/the-rice-fields-hold-the-sky/source/pigment.py) · [Artwork record](../../examples/the-rice-fields-hold-the-sky/evidence.json)
- *A Bell Full of Rain* uses NumPy to calculate the direction, coverage and paint load of the oil strokes. [Artwork and rerun instructions](../../examples/a-bell-full-of-rain/README.md) · [Artwork record](../../examples/a-bell-full-of-rain/evidence.json)
- *A Watershed in Morning Light* uses NumPy to construct the editable elevation model and calculate hillshading, drainage and view projection. [Terrain source](../../examples/a-watershed-in-morning-light/source/terrain.py) · [Artwork record](../../examples/a-watershed-in-morning-light/evidence.json)
