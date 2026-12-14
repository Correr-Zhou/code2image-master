/* Rebuild the native geometry, then print it at publication size. */
const { spawnSync } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');
const { Resvg } = require('@resvg/resvg-js');
const { PNG } = require('pngjs');
const parameters = require('./parameters.json');
const svg = path.join(__dirname, 'artwork.svg');
const output = path.resolve(process.argv[2] || 'final.png');
if (!process.argv.includes('--svg-only-input')) {
  const result = spawnSync('python3', ['-B', path.join(__dirname, 'compose.py'), svg], {stdio:'inherit'});
  if (result.status !== 0) process.exit(result.status || 1);
}
const [width,height] = parameters.canvas;
const render = new Resvg(fs.readFileSync(svg), {fitTo:{mode:'width',value:width}}).render();
const print = PNG.sync.read(render.asPng());
if (print.width !== width || print.height !== height) throw new Error('Unexpected canvas size');
let state = parameters.seed >>> 0;
function sample() {
  state ^= state << 13;
  state ^= state >>> 17;
  state ^= state << 5;
  return (state >>> 0) / 4294967296;
}
// Continuous paper tooth in the print. Keep the same grain phase on a rerun.
const amount = parameters.print_grain;
for (let i = 0; i < print.data.length; i += 4) {
  const noise = (sample() + sample() + sample() - 1.5) * amount * 1.65;
  for (let c = 0; c < 3; c++) {
    print.data[i+c] = Math.max(0,Math.min(255,Math.round(print.data[i+c]+noise)));
  }
}
fs.writeFileSync(output, PNG.sync.write(print, {colorType:2, deflateLevel:9}));
