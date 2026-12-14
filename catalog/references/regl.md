# regl

When you need to alternate between a pass that updates a texture and one that displays it, you can create a command with `regl({...})` and declare `vert`, `frag`, `attributes`, `uniforms` and `count` together. Allocate resources that stay constant from frame to frame at creation time. When many instances share a mesh, you can use `instances` to set the instance count on WebGL 1 with `ANGLE_instanced_arrays` support. Set `divisor: 1` for attributes that vary per instance. Use `regl.prop(...)` to pass the read texture, target framebuffer or time into the command at each invocation.

Create two `regl.framebuffer` objects of the same size. At each step, sample from A’s color texture and write to B. Once the step is complete, swap the A/B references, then display the latest result or read it back with `regl.read`. Record the seed, iteration count, texture filtering method and GLSL source so you can reproduce any step. A bitmap can convey only the final pixels.

If the simulation values stop updating, print whether the current step uses the same resource for reading and writing, along with the width, height and texture type of both FBOs. Sample a few pixel values at a fixed step count to check for changes. Sampling a floating-point texture and writing to it as a color attachment require different capabilities. You should check the necessary extensions in the current context.
