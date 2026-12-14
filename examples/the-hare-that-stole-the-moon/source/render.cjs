const fs = require('fs');
const {Resvg} = require('@resvg/resvg-js');
const [input, output] = process.argv.slice(2);
fs.writeFileSync(output, new Resvg(fs.readFileSync(input)).render().asPng());
