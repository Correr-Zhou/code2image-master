# Face layout and shading for low-poly models

## Allocate vertices at visible changes in direction

From the camera's viewpoint, mark the places where the contour changes direction, such as the angle from a bird's back to its tail or the notch of a valley. Build structural ridges that span the two sides. Merge faces on a roughly flat flank or hillside, comparing the silhouette at each step. If a knee looks like a polygonal spike, arrange the vertices near the joint in two loops along the direction of flexion and extension, leaving enough width for the weight-bearing surface. The overall turn of the form should register before the pattern of triangles.

## Make normals and face edges agree

Use a consistent winding order for face vertices. Take the cross product of two edges and normalize it, then shade the whole face with that normal. If the engine uses vertex normals, you can split the normals at creases or enable flat shading. Turn off textures and rotate a directional light. The value should stay uniform within each face, while the two sides of a crease change in value according to their orientation. If the whole body looks like an inflated balloon, first check whether shared normals are being smoothly interpolated.

## Distinguish materials through face orientation

On stratified rock, broad faces can extend along the bedding. On cut wood, the boundaries of the end face should meet at the corners of the outline. Give each material a basic color range. Allow light to create differences first, then make small local variations for an individual mineral stratum or a patch of fur. If each triangle jumps to a different color and the surface looks speckled, lock the material color. Check whether vertex jitter has tilted what should be a continuous run of faces in different directions.
