# SkSL

To vary the fill of an existing Skia path with position or distort a child texture, you can write a runtime shader with `half4 main(float2 p)`. The parameter `p` holds the shader’s local coordinates. Declare a child shader with `uniform shader child` and sample it with `child.eval(p)`. When sampling an image child shader, first convert the coordinates using its local matrix and pixel dimensions.

The host compiles the shader with `SkRuntimeEffect::MakeForShader`, binds the declared uniforms and child shaders, builds a `SkShader` and passes it to `SkPaint`. It then draws the geometry to be filled on `SkCanvas`. The runtime shader computes the color inside the shape. The Skia host handles the surface dimensions, compositing, snapshots and file encoding. Deliver the source files together with the host, child resources and parameters.

If stray colors appear on translucent edges, check whether the returned color is premultiplied by α. First read `errorText` in the compilation result. Check the uniform names and dimensions and the order of the child shaders one by one, then use the object’s local coordinate range to work out where the samples should fall.
