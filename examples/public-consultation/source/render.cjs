// Rasterize the editable publication master. Dimensions are native to the SVG.
const fs = require('node:fs');
const path = require('node:path');
const { tmpdir } = require('node:os');
const { execFileSync } = require('node:child_process');
const { Resvg } = require('@resvg/resvg-js');
function loadDrawing() {
  const defaultSvg = path.join(__dirname, 'artwork.svg');
  if (fs.existsSync(defaultSvg)) return fs.readFileSync(defaultSvg);
  const scratch = fs.mkdtempSync(path.join(tmpdir(), 'consultation-svg-'));
  try {
    const generatedSvg = path.join(scratch, 'artwork.svg');
    execFileSync('python3', [path.join(__dirname, 'generate.py'), generatedSvg], { stdio: 'inherit' });
    return fs.readFileSync(generatedSvg);
  } finally {
    fs.rmSync(scratch, { recursive: true, force: true });
  }
}

const master = loadDrawing();
const output = process.argv[2] || 'render.png';
fs.writeFileSync(output, new Resvg(master).render().asPng());
