// From the native drawing: node render.cjs output.png
// From a manually edited SVG: node render.cjs output.png --from-svg drawing.svg
const fs = require('node:fs');
const {Resvg} = require('@resvg/resvg-js');
const {compose} = require('./painting.cjs');

const [output = 'render.png', option, svgFile] = process.argv.slice(2);
if (option && (!['--from-svg', '--write-svg'].includes(option) || !svgFile)) {
  throw new Error(
      'Expected an output PNG and optionally --from-svg or --write-svg followed by an SVG path.');
}
const drawing = option === '--from-svg' ? fs.readFileSync(svgFile, 'utf8') : compose();
if (option === '--write-svg') fs.writeFileSync(svgFile, drawing);
const renderer = new Resvg(drawing, {font: {loadSystemFonts: false}});
fs.writeFileSync(output, renderer.render().asPng());
