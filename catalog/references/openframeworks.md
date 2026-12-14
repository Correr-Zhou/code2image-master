# openFrameworks

For fixed-size output from an existing installation driven by C++ or from a real-time geometry program, you can allocate an `ofFbo` in `ofApp::setup()` and advance the input or simulation in `update()`. In `draw()`, call `fbo.begin()` and `ofClear(...)`, draw an `ofPath` or `ofMesh`, then call `fbo.end()`. To preview the result in the window, just draw the FBO texture.

Call `fbo.readToPixels(pixels)` only on a frame you want to save, and use `ofSaveImage(pixels, filename)` to write the PNG. Frequent GPU readbacks block the real-time loop. Deliver the C++ project, framework version, `addons.make` (if you use addons) and `bin/data`. These source files let the recipient reconstruct the mesh and interaction parameters.

If the export dimensions change when the window is resized, check the width and height passed to `allocate` at allocation time. Before reading back, record `fbo.isAllocated()`, the FBO dimensions and the `ofPixels` channel count. Running without a window still requires a compatible graphics context.
