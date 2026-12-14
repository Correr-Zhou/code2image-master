# Cinder

If you have a C++ / OpenGL project and want to share geometry and shaders, you can prepare a `gl::GlslProg` in `App::setup()` and use `gl::Batch::create` to pair it with a `geom` geometry source. Create a `gl::Fbo` for an independently sized output. Inside `draw()`, use `gl::ScopedFramebuffer`, `gl::ScopedViewport` and `gl::ScopedMatrices` to limit state changes to this draw pass. Set the camera before calling `batch->draw()`.

The FBO color texture can go straight to the next stage of GPU processing. When you need an 8-bit PNG, use `fbo->readPixels8u(fbo->getBounds())` to obtain a CPU-side surface, then pass it to `writeImage` for encoding according to the file extension. Deliver the project, shader files, resource directory and camera parameters so the mesh or lighting can be adjusted. Capturing only a screenshot of the window carries the display scaling and window dimensions into the deliverable.

If the view occupies only one corner after switching FBOs, compare the target width and height, the actual viewport and the camera aspect ratio. Binding a new framebuffer does not itself update the projection frustum to match. Check the shader compilation log and attribute semantics, then investigate whether the vertex data was successfully bound to the `Batch`.
