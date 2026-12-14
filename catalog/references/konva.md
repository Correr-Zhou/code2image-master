# Konva

When you need selection handles, hit detection for dragging, and layers that redraw independently, create a `Konva.Stage`, bind it to its container, and set its logical dimensions. Put the static background and the interactive nodes in separate `Layer` objects. Add nodes such as `Group`, `Rect`, and `Text` to a layer, and use `transformer.nodes([shape])` to attach the transformer to the current selection. You can set `listening: false` on a static layer to skip hit detection for that layer.

When resizing, `Transformer` primarily changes `scaleX` / `scaleY`. If the application stores an object's dimensions as width and height, apply the scale factors to those dimensions at `transformend` and reset the scale, or explicitly include the scale in the data model. Hide the editing handles before exporting a bitmap. Choose the pixel dimensions with an explicit ratio, as in `stage.toDataURL({ pixelRatio: 2 })`.

For a simple scene, you can save the result of `stage.toJSON()` and load it with `Konva.Node.create`. For a complex editor, it is preferable to save the application's own nodes, image asset keys, and binding code, then rebuild the stage. When debugging a reload, compare the node IDs, transforms, and `getClientRect()` results one by one, and check that images and events have been rebound.
