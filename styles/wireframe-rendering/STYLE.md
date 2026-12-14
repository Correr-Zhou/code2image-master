# Wireframe rendering

Mesh lines should show the viewer which way a surface turns and where it has an opening or changes cross section. An engineering-style wireframe describes the form through visible edges. It can also retain fainter hidden lines to explain the internal assembly. First decide how far into the structure the viewer needs to see.

**Mesh study** Choose a shell with an opening or a bent pipe. Mark the silhouette, the cross-sectional rings, and a few lengthwise edges connecting them. Try two versions, one in which solid surfaces hide the edges behind them and one with a see-through wireframe. Choose the projection and treatment of occlusion that explain the structure.

**Rendering** Extract the mesh edges from the model topology and suppress diagonals from triangulation within faces as needed. Control the line weight and value of silhouettes, structural edges, and hidden edges separately so edges on the far side do not show through the front and upset the visual hierarchy. At thumbnail size, front, back, and openings should be distinguishable at a glance. [Topology and depth handling](techniques.md)
