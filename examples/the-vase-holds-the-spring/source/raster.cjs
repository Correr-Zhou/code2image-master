const fs = require('fs');
const {Resvg} = require('@resvg/resvg-js');
const renderer = new Resvg(fs.readFileSync(process.argv[2]), {fitTo: {mode:'width', value:Number(process.argv[4])}});
fs.writeFileSync(process.argv[3], renderer.render().asPng());
