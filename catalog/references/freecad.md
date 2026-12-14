# FreeCAD

First establish dimensions with sketch constraints or Part primitives. Keep the solids' local coordinates separate from the Placement of the entire assembly. Parts needed for section or exploded views share the same set of mating faces and axes. After creating objects in Python, call `doc.recompute()`, then inspect each solid using its Shape's BoundBox, Volume and `isValid()`.

To preserve the modeling history, deliver the FCStd file and script. You can include a STEP file for geometry exchange. Use TechDraw pages to arrange projections, dimensions or sections. Workbench availability varies across GUI and headless builds. If the geometry passes its checks but the projection axes do not line up, check the view direction and each part's Placement first.

[Official documentation](https://www.freecad.org/manual/)
