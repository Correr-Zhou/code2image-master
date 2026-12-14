# nannou

In nannou 0.19, for example, `Model` can hold the simulation state of particles or curves, and `nannou::app(model).update(update).run()` advances it. Register `view` when creating the window. In that function, use `app.draw()` to obtain a `Draw`, submit primitives with `draw.polyline().points(...)` or `draw.ellipse().x_y(...)`, then call `draw.to_frame(app, &frame)` and handle any errors.

The origin of the window’s logical coordinate system is usually at the center, with the y-axis pointing up. Map data with a top-left origin to `app.window_rect()` and use the rectangle’s `left()` and `top()` to check the two reference points. On high-DPI displays, the window has separate dimensions in logical points and physical pixels. In a multi-window application, you also need to get the bounds for the target window ID.

At the chosen frame, call `capture_frame("frame.png")` on the target window and allow time for the asynchronous capture to finish. Deliver the Cargo project, dependency lockfile, initial state and frame number. If the geometry changes on replay, record how many steps each `update` actually advances and compare the first two model coordinates to locate differences in the time step or random sequence.
