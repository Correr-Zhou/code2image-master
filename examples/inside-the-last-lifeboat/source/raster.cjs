const fs = require('fs');
const { Resvg } = require('@resvg/resvg-js');
const { fontPath } = require('./font-assets.cjs');
const [input,output,width] = process.argv.slice(2);
const renderer = new Resvg(fs.readFileSync(input),{fitTo:{mode:'width',value:Number(width||2560)},font:{loadSystemFonts:false,fontFiles:[fontPath('fonts/DejaVuSans.ttf')]}});
fs.writeFileSync(output,renderer.render().asPng());
