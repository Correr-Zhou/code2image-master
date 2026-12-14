const fs = require('node:fs');
const {Resvg} = require('@resvg/resvg-js');
const [svg, png, width] = process.argv.slice(2);
const raster = new Resvg(fs.readFileSync(svg), {fitTo: {mode: 'width', value: Number(width)}});
fs.writeFileSync(png, raster.render().asPng());
