# p5.js · Procedural sketches and still-frame export

When a pattern needs to be regenerated or you want to deliver a particular frame of an animation, you can save the composition parameters together with the target frame. Use `setup()` to create the canvas and set its logical pixel dimensions and the required pixel density. Update the graphics in `draw()` and call `noLoop()` once drawing is complete for the chosen frame. If you can compute all the primitives during initialization, you can also draw directly in `setup()` and stop the loop. Fix the seed and input data so you can reproduce sketches that use noise or random arrangements. [Getting started with p5.js](https://p5js.org/tutorials/get-started/)

Declare the locked npm module and local route in the browser project, give the canvas a parent container, and wait for the fonts and images used in the sketch to load before exporting. Editing objects or selecting a different frame requires the sketch and parameters. The exported PNG contains only pixels.

The earlier environment self-check exercises p5 2.4.0’s basic drawing API by drawing a rectangle on a 64 × 48 canvas, stopping the loop and reading a pixel with `p.get(15, 15)`. [Self-check source](../../scripts/conda/probe.mjs)
