# GLSL/WebGL

When position, time, and parameters can determine each output pixel directly, create a WebGL context in the host JavaScript, compile the vertex and fragment shaders, and link them into a `WebGLProgram`. Draw a triangle that covers the viewport and pass the actual drawing buffer resolution and a fixed time value as uniforms. To generate a tileable procedural pattern, you can use `fract` to map local coordinates into a single repeating unit, then calculate line spacing or color bands. The `viewport` should use the drawing buffer's width and height in pixels.

When using GLSL ES 3.00 in WebGL 2, put `#version 300 es` on the first line and declare an `out vec4` for the fragment shader's own output. Keep the GLSL source, geometry inputs, and host program. The output can be an FBO texture for the next pass to sample, or the host can encode it as PNG. `readPixels` starts at the lower left. Before passing the data to an array encoder with a top-left origin, arrange the rows in the order the target expects.

If the screen is black, first read `COMPILE_STATUS`, `LINK_STATUS`, and the compilation and linking logs. Then check `checkFramebufferStatus`, the active uniforms, and the viewport. `canvas.clientWidth` gives the width in CSS pixels. On high-DPI displays, it often differs from the width actually used for sampling.
