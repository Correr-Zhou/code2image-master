/* Build the native vector document, then rasterize it at publication dimensions. */
'use strict';

const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawnSync } = require('node:child_process');
const { Resvg } = require('@resvg/resvg-js');

const output = path.resolve(process.argv[2] || 'rendered.png');
const svgCopy = process.argv[3] && path.resolve(process.argv[3]);
const scratch = fs.mkdtempSync(path.join(os.tmpdir(), 'one-floor-too-high-'));
try {
  const svg = path.join(scratch, 'illustration.svg');
  const result = spawnSync(
    process.env.PYTHON || 'python3',
    ['-B', path.join(__dirname, 'artwork.py'), svg],
    { stdio: 'inherit' }
  );
  if (result.error) throw result.error;
  if (result.status !== 0) throw new Error('The native drawing did not finish.');
  const vector = fs.readFileSync(svg);
  const renderer = new Resvg(vector, { fitTo: { mode: 'width', value: 2560 } });
  fs.writeFileSync(output, renderer.render().asPng());
  if (svgCopy) fs.writeFileSync(svgCopy, vector);
} finally {
  fs.rmSync(scratch, { recursive: true, force: true });
}
