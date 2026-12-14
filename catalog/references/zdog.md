# Zdog

When a small icon needs only an orthographic view, round-capped strokes, and rotation of the whole icon, create a `Zdog.Illustration({element: ...})`. Attach an `Anchor` to the parent node and use `addTo` to attach shapes such as `Shape`, `Ellipse`, and `Box` to the anchor. The 3D points in `Shape.path` determine the outline, and `stroke` determines its thickness. Setting `Anchor.rotate` on the parent lets you rotate its child parts together.

After setting the target angle, call `updateRenderGraph()`. If the target is an SVG element, you can serialize the projected paths. If the target is a canvas, you can extract the pixels. Deliver the source code and rotation angles so downstream users can adjust the view and add or remove parts. The exported SVG makes it easy to edit the 2D outlines for that view.

Depth sorting treats each shape as a unit, so long outlines that cross can obscure each other in the wrong order. Hold the rotation angle fixed. For each of the two conflicting shapes, list the range of z values spanned by its endpoints and the group it belongs to. If their depth ranges overlap, you can split the outlines at the overlap so each segment is sorted separately.
