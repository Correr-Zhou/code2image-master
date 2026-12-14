const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const { Resvg } = require('@resvg/resvg-js');

const output = path.resolve(process.argv[2] || 'final.png');
const suppliedSvg = process.argv[3];
const scratch = fs.mkdtempSync(path.join(os.tmpdir(), 'weight-of-the-bell-'));

try {
  const svg = suppliedSvg ? path.resolve(suppliedSvg) : path.join(scratch, 'plate.svg');
  if (!suppliedSvg) {
    execFileSync('python3', ['-B', path.join(__dirname, 'paint.py'), svg], {
      stdio: 'inherit'
    });
  }
  const raster = new Resvg(fs.readFileSync(svg), {
    fitTo: { mode: 'width', value: 2560 }
  }).render();
  fs.writeFileSync(output, raster.asPng());
} finally {
  fs.rmSync(scratch, { recursive: true, force: true });
}
