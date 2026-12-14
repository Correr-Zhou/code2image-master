# WGSL/WebGPU

To update a 2D field with parallel workgroups or draw GPU results to the screen in a subsequent step, the host first obtains a `GPUAdapter` and a `GPUDevice` and loads the WGSL with `createShaderModule`. Mark the compute entry point with `@compute @workgroup_size(...)`. For `dispatchWorkgroups`, round the workgroup counts up to cover the target dimensions and exclude out-of-bounds invocations in the shader. For display, you can create a separate render pipeline with `@vertex` and `@fragment` stages.

Match `@group` / `@binding`, resource types and shader stage visibility to the host’s bind group. A later pass can use the texture produced by the compute pass. To write a file, you can use `copyTextureToBuffer` on a texture with `COPY_SRC` usage, then use `mapAsync` to read the data back to the CPU for encoding. For multirow copies, align `bytesPerRow` to 256 bytes and strip the padding from each row before passing the pixels to the image encoder.

Keep the WGSL, JS, resource layout and input parameters. The shader alone has no canvas or export entry point. If something fails, read `GPUShaderModule.getCompilationInfo()`, use `device.pushErrorScope('validation')` / `popErrorScope()` to catch pipeline or resource errors, then print the dispatch range and the actual texture dimensions.
