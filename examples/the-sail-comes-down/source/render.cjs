const fs = require('node:fs');
const {draw} = require('./plate.cjs');
const {print} = require('./press.cjs');
const output = process.argv[2] || 'final.png';
const svg = draw(true);
if (process.argv[3]) fs.writeFileSync(process.argv[3], svg);
print(svg, output);
