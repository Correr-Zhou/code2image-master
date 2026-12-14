const fs = require('node:fs');
const { Resvg } = require('@resvg/resvg-js');
const path = require('node:path');
const artwork = path.join(__dirname, 'painting.svg');
const output = process.argv[2] || 'final.png';
let svg;
try {
  svg = fs.readFileSync(artwork);
} catch (error) {
  if (error.code !== 'ENOENT') throw error;
  svg = require('./generate.cjs');
}
fs.writeFileSync(output, new Resvg(svg).render().asPng());
