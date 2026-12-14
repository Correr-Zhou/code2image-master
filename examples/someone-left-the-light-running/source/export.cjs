const fs = require('fs');
const {Resvg} = require('@resvg/resvg-js');
let [svg, png, width] = process.argv.slice(2);
fs.writeFileSync(png, new Resvg(fs.readFileSync(svg), {fitTo: {mode: 'width', value: Number(width)}}).render().asPng());
