const fs = require('node:fs');
const { spawnSync } = require('node:child_process');
const { Resvg } = require('@resvg/resvg-js');

const output = process.argv[2] || 'output.png';
const result = spawnSync('python3', ['-B', 'paint.py', 'artwork.svg'], { stdio: 'inherit' });
if (result.status !== 0) process.exit(result.status || 1);
const drawing = fs.readFileSync('artwork.svg');
fs.writeFileSync(output, new Resvg(drawing).render().asPng());
