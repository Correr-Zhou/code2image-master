const fs = require('fs');
const { Resvg } = require('@resvg/resvg-js');
const [input,output,width] = process.argv.slice(2);
const render = new Resvg(fs.readFileSync(input), {fitTo: {mode:'width',value:Number(width)}});
fs.writeFileSync(output,render.render().asPng());
