/* Rasterize the editable SVG. No browser, fonts or external assets required. */
const { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } = require('node:fs');
const { join } = require('node:path');
const { tmpdir } = require('node:os');
const { execFileSync } = require('node:child_process');
const { Resvg } = require('@resvg/resvg-js');

function loadDrawing(input) {
  const defaultSvg = join(__dirname, 'island.svg');
  if (input || existsSync(defaultSvg)) return readFileSync(input || defaultSvg);
  const scratch = mkdtempSync(join(tmpdir(), 'island-svg-'));
  try {
    const generatedSvg = join(scratch, 'island.svg');
    execFileSync('python3', [join(__dirname, 'draw.py'), generatedSvg], { stdio: 'inherit' });
    return readFileSync(generatedSvg);
  } finally {
    rmSync(scratch, { recursive: true, force: true });
  }
}

const image = new Resvg(loadDrawing(process.argv[3]), { font: { loadSystemFonts: false } });
writeFileSync(process.argv[2] || 'final.png', image.render().asPng());
