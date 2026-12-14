# Edge selection, depth, and line weight in wireframes

## Match the mesh density to the surface structure

Place cross-sectional rings along a bent pipe, with more rings where the bend is tight and fewer along nearly straight sections, then connect corresponding vertices on successive rings. Keep a closed boundary around each circular opening. On a triangulated mesh, you can use the original polygon flags to output only the structural edges, or pick out creases by the angle between adjacent face normals. Hide one secondary ring and see whether the silhouette suffers. Where lines are so dense that they look like a fill, you can omit some lines first, then decide whether to change the mesh.

## Separate visible and occluded edges

First render the surfaces of the closed model to the depth buffer, writing depth only. Then project the edges, compare the depth of each fragment with the surface depth, and display the segments that lie close to the visible surface. When you need a view of the internal structure, draw the occluded segments separately as thin, pale lines or as dashes. If the near-side mesh flickers or breaks up, check depth precision and whether the lines coincide with the surfaces. Apply a small offset appropriate to the scene scale. Too large an offset can bring lines from the far side through to the front. Check the far side of a thin edge to verify the offset.

## Update the silhouette with the viewpoint

Candidates for silhouette lines include outer boundaries and edges shared by a front-facing and a back-facing face. For a smooth surface, the model should have enough segments around the outer rim. Use finer interior lines to show the surface orientation. Set the target output size, then check the line spacing in the distance. Near-side silhouettes can take a stronger line, but there should still be discernible open space deep inside an opening. If every face looks transparent, first try lowering the contrast of the hidden edges or keeping only the set of hidden edges that explains the internal structure.
