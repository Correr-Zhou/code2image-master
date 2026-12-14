const fs = require('node:fs');
const { fontFiles } = require('./font-assets.cjs');
const { Resvg } = require('@resvg/resvg-js');
const [input, output, width = '2560'] = process.argv.slice(2);
const svg = new Resvg(fs.readFileSync(input), {fitTo:{mode:'width',value:Number(width)},font:{loadSystemFonts:false,fontFiles:fontFiles('type')}});
fs.writeFileSync(output, svg.render().asPng());
