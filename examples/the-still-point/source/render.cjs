'use strict';

const fs = require('node:fs');
const { Resvg } = require('@resvg/resvg-js');
const { PNG } = require('pngjs');
const { draw } = require('./draw.cjs');

const output = process.argv[2] || 'final.png';
const svg = process.argv[3] ? fs.readFileSync(process.argv[3]) : draw();
const width = 2560;
const height = 1440;
const scale = 3;
const render = new Resvg(svg, {
  fitTo: { mode: 'width', value: width * scale },
  font: { loadSystemFonts: false },
  shapeRendering: 2
}).render();
if (render.height !== height * scale) throw new Error('Expected a 16:9 SVG.');
const pixels = render.pixels;
const png = new PNG({ width, height });
const area = scale * scale;

// Average all nine coverage samples per publication pixel. The sheet is
// opaque; using RGB PNG keeps the paper the same color in every viewer.
for (let y = 0; y < height; y++) {
  for (let x = 0; x < width; x++) {
    let red = 0, green = 0, blue = 0;
    for (let dy = 0; dy < scale; dy++) {
      let i = 4 * ((scale * y + dy) * render.width + scale * x);
      for (let dx = 0; dx < scale; dx++, i += 4) {
        red += pixels[i];
        green += pixels[i + 1];
        blue += pixels[i + 2];
      }
    }
    const dest = 4 * (y * width + x);
    png.data[dest] = Math.round(red / area);
    png.data[dest + 1] = Math.round(green / area);
    png.data[dest + 2] = Math.round(blue / area);
    png.data[dest + 3] = 255;
  }
}
fs.writeFileSync(output, PNG.sync.write(png, {colorType: 2, deflateLevel: 9}));
