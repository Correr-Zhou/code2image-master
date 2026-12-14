# p5.brush module

The full environment declares standalone **p5.brush 3.0.0**. Serve `dist/brush.esm.js` from the declared package and confirm that the browser supplies WebGL2. Check the installed version before using its API. Keep the source and seed, and flush the brush operations before signaling readiness.

A browser profile may install the locked npm package privately and reuse prepared Chromium. Explicitly parent the canvas beneath the HTML text layer; a late-inserted canvas can cover titles. Use declared seeds for randomness/noise, but record actual graphics support, page errors and readiness. Raster brush marks are not editable SVG objects; a seed does not imply identical pixels across browser/GPU versions.

[Official standalone API documentation](https://github.com/acamposuribe/p5.brush)

## Coordinate-safe starting point

The standalone canvas origin is centred. For SVG or top-left scene coordinates, translate once by (-width/2,-height/2), then author all geometry in logical pixels. Keep the same viewBox and aspect ratio across SVG/brush layers. Scale all layers with the finished composition for larger exports.

```js
import * as brush from './assets/brush.esm.js'; // copy the installed standalone build
const width=800, height=1000;
const canvas=brush.createCanvas(width,height,{parent:'#paint',pixelDensity:1});
brush.seed(23); brush.noiseSeed(23);
brush.clear(); // transparent background for an SVG composite
brush.translate(-width/2,-height/2);
brush.noStroke(); brush.noHatch();
// The scene supplies geometry, color and opacity; choose material behavior separately.
brush.fill(authoredColor,authoredOpacity);
brush.polygon(authoredPlanePoints);
brush.render(); // flush before saving; then signal readiness
const png=canvas.toDataURL('image/png');
window.paintReady=true;
```

Consult the installed version’s API for material controls and record the library version with the editable source.

For mixed SVG: place opaque rear/foreground planes deliberately, clip pigment to its object's visibility where needed, and reserve text/critical gaps. Clip pigment at the geometry boundary before compositing it with the paper. Wait for the readiness signal, font loading and brush rendering. Inspect the alignment of SVG and brush layers at the output dimensions.

## Painting a complete scene with transparent brushstrokes

Pass authored planes to `polygon` to fill the main shapes, then add structural strokes with `spline`. Adjust opacity and bleed independently for each visible material. Call `render()` before capturing the final frame.
