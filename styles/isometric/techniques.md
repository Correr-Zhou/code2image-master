# Coordinates and stacking in an isometric scene

## Use three basis vectors of equal length

Taking downward as positive on the screen’s vertical axis, you can use the basis vectors ex=(√3/2, 1/2), ey=(−√3/2, 1/2) and ez=(0, −1). For world coordinates (x,y,z), multiply x·ex + y·ey + z·ez by a uniform scale factor and add the result to the origin. First draw a unit box to check the lengths of all three sets of edges. If a floor of a building narrows as it recedes, generate the distant vertices with the same linear projection. A 3D camera can use orthographic projection looking along a space diagonal.

## Construct circles, stairs and building corners in their own planes

For a round tabletop, first sample a ring of points in the horizontal plane, then project them to form an ellipse. For a wall clock, sample the points in the chosen vertical plane. Project the front edge of each step in turn, using the same tread depth and rise throughout. If the stairs look upside down, restore the vertical riser at the front of each step and keep its value close to that of other vertical faces with the same orientation. The last step should meet the landing at exactly its elevation.

## Work out occlusion where several objects interlock

Record the footprint and height of each mass. Draw the faces that are definitely behind the others first. Where a long railing winds past two pieces of furniture, one near and one far, you can split it at the overlaps and draw it segment by segment. A 3D view with a depth buffer can render the forms directly from their actual positions. Sorting whole objects by their centers gives the wrong order for long objects. Inspect table legs, the near corner of a wall and the soles of the figures’ feet to see whether they actually end at the surfaces that should hide them.
