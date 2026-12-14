# Pillow module

Use explicit RGB or RGBA modes for drawing, compositing and encoding. An RGBA drawing fill has different alpha behavior depending on the target image and the draw mode. Keep timestamps and color metadata consistent when comparing exact output. [Official ImageDraw documentation](https://pillow.readthedocs.io/en/stable/reference/ImageDraw.html)

## Pigment masks and local edits

For each object that needs local adjustment, draw an `L` mask the same size as the image. A value of 0 leaves the underlying layer visible, 255 gives full coverage, and intermediate grays control the blend. Establish which objects occlude the background before layering translucent pigment within the visible regions. Keep the original silhouette mask when softening wet edges so you can compare local changes against unchanged areas.

- *A Blue the Sea Sent* uses Pillow for the colored pencil marks, masks and raster layers that distinguish the materials around the cobalt shard. [Artwork and rerun instructions](../../examples/a-blue-the-sea-sent/README.md) · [Artwork record](../../examples/a-blue-the-sea-sent/evidence.json)
- *The Clouds Leave a Passage* uses Pillow to draw controlled marks and composite its wash layers. [Artwork and rerun instructions](../../examples/the-clouds-leave-a-passage/README.md) · [Artwork record](../../examples/the-clouds-leave-a-passage/evidence.json)
- *Before the First Shift* draws on a 320 × 180 grid and uses Pillow to enlarge each logical pixel to an 8 × 8 block with nearest-neighbor sampling. [Artwork and rerun instructions](../../examples/the-last-tram-beneath-the-snow/README.md) · [Artwork record](../../examples/the-last-tram-beneath-the-snow/evidence.json)
