const fs = require('node:fs');
const { fontPath } = require('./font-assets.cjs');
const { Resvg } = require('@resvg/resvg-js');
const { compose } = require('./poster.cjs');
const parameters = require('./parameters.json');

const [destination = 'poster.png', svgDestination] = process.argv.slice(2);
const artwork = compose(parameters);
const renderer = new Resvg(artwork, {
  font: { loadSystemFonts: false, fontFiles: [fontPath('assets/LiberationSans-Bold.ttf')] }
});
fs.writeFileSync(destination, renderer.render().asPng());
if (svgDestination) fs.writeFileSync(svgDestination, artwork);
