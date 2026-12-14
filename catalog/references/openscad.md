# OpenSCAD

Use module definitions for the parts so they share hole diameters, wall thicknesses and mating centers. Use union to add material, difference to cut holes and intersection to keep the shared region. Extend the cutting solid slightly past the boundary to reduce ambiguity in Boolean operations on coplanar faces. Use `projection(cut=true)` to take a section at z=0. For a different section orientation, transform the model first.

Keep the .scad source and parameters. You can use `assert` to check that the inner diameter is smaller than the outer diameter, the wall thickness is positive and the mating positions still lie on the same axis. Before exporting SVG/DXF, verify that the top-level geometry is a 2D outline. STL retains only the triangle mesh. Further dimensional changes require the source model.

[Official documentation](https://openscad.org/documentation.html)
