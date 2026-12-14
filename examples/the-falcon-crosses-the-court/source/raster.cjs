const fs = require('node:fs');
const { Resvg } = require('@resvg/resvg-js');
const [input, output, width = '2560'] = process.argv.slice(2);
const picture = new Resvg(fs.readFileSync(input), {
  fitTo: { mode: 'width', value: Number(width) },
  font: { loadSystemFonts: false }
});
fs.writeFileSync(output, picture.render().asPng());
