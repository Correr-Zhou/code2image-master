# canvas-sketch

When the same sketch needs to fit an on-screen preview and export at specified print dimensions, put `dimensions`, `units` and `pixelsPerInch` in `settings`. The sketch function called by `canvasSketch(sketch, settings)` can return a render callback that takes `context`, `width`, `height` and `playhead` from its arguments. Construct shapes in logical units. Preview scaling affects only the display.

Keep the seed, sampled layout values or deterministic random function in reproducible state so redrawing for a preview or export does not consume fresh random numbers each time. By default, you can export the canvas pixels. If you also need editable paths, the sketch must build SVG text from the same geometry data and return `data` and `extension` as specified by the export API. Deliver the script and settings. For a sequence, you should also retain the frame rate, duration and frame numbers.

Print the logical dimensions, `canvasWidth` / `canvasHeight`, seed and first set of control points for the current callback. When the logical dimensions are in inches or centimeters, first convert them using `pixelsPerInch` and check the actual pixel dimensions of the export. Do not infer those dimensions from the element's CSS width and height in the browser.
