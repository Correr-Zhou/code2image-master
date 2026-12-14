// Render the editable drawing, or rasterize an SVG edited in a vector editor.
const fs = require('node:fs');
const path = require('node:path');
const { parseArgs } = require('node:util');
const { Resvg } = require('@resvg/resvg-js');
const { fontPath } = require('./font-assets.cjs');

const { values } = parseArgs({
  options: {
    output: { type: 'string', default: 'poster.png' },
    'write-svg': { type: 'string' },
    'from-svg': { type: 'string' },
    parameters: { type: 'string', default: path.join(__dirname, 'parameters.json') }
  }
});

const svg = values['from-svg']
  ? fs.readFileSync(values['from-svg'], 'utf8')
  : require('./draw.cjs').draw(JSON.parse(fs.readFileSync(values.parameters, 'utf8')));
const renderer = new Resvg(svg, {
  font: {
    loadSystemFonts: false,
    fontFiles: [fontPath('assets/LiberationSans-Bold.ttf')]
  }
});
if (values['write-svg']) fs.writeFileSync(values['write-svg'], svg);
fs.writeFileSync(values.output, renderer.render().asPng());
