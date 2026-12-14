# Two.js

If the same set of 2D anchor points needs to drive a web animation and provide an SVG of a particular frame, you can have the drawing function accept a `Two` instance. Choose `Two.Types.svg`, `Two.Types.canvas` or `Two.Types.webgl` when creating the instance. Use `makePath` to create contours and `makeGroup` to group child objects. Apply local translations and rotations to the parent group and retain the anchor points of each child.

When controlling a still frame manually, first set the target state, then call `two.update()`. The SVG renderer writes the scene to `two.renderer.domElement`. You can serialize that root element. The DOM elements for Canvas and WebGL provide pixel output. Deliver the source code for the anchor points, groups and timing parameters so that another frame or renderer can be selected.

If the code can find a new node but the exported SVG omits it, check its `parent`, the selected `two.type` and when `update()` is called. Then count the `path` and `g` elements in the root. Coordinates within a group must be interpreted together with the parent transform.
