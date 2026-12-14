const fs = require('node:fs');
const { Resvg } = require('@resvg/resvg-js');
const [input, output, width = '2560'] = process.argv.slice(2);
const svg = fs.readFileSync(input);
const renderer = new Resvg(svg, { fitTo: { mode: 'width', value: Number(width) }, font: { loadSystemFonts: false } });
fs.writeFileSync(output, renderer.render().asPng());
