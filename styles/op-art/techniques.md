# Drawing techniques for Op art

## Decide on viewing size and reference frequency first

In the thumbnail, use just a few bands of equal width and a single area of variation. Choose a base period wide enough at the target pixel or print dimensions for bands of both colors to remain distinct in the undeformed area. For a bulge, choose a center and radius. For an implied edge, choose the boundary between regions and the phase difference across it. Vary just one quantity at first. If color, rotation, and density all change together, it becomes hard to tell what causes the illusion.

## Ease the deformation in and out

For a bulging grid, you can start with evenly spaced points. Displace each point radially according to its distance from the center, bringing the displacement smoothly to zero at the rim of the circle. Connect the displaced points along every full row and column, and check that neighboring lines do not cross unintentionally. For a phase shift, keep the direction and period constant. Offset the bands on one side of the mask by half a period or less relative to those on the other side, so a dark band meets a light one. Keep the surrounding reference area continuous.

## Check which stripes you actually see after export

Inspect the densest area at the target size. Render the edges at a higher sampling rate, then reduce the image to its finished size. If a jumble of moiré appears only at a particular zoom level, widen the narrowest gaps and reduce the amplitude of the deformation. If the bulge looks like a disk pasted on top, widen the transition between the center of the deformation and the undeformed area. If you need to overlay type, leave a quiet area for it so the letter strokes stay distinct from the bands.
