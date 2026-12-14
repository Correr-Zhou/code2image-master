const fs = require('node:fs');
const { Resvg } = require('@resvg/resvg-js');
const [input, output, width] = process.argv.slice(2);
const renderer = new Resvg(fs.readFileSync(input), {fitTo:{mode:'width',value:Number(width)},font:{loadSystemFonts:false}});
fs.writeFileSync(output, renderer.render().asPng());
