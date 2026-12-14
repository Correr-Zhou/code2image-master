const { execFileSync } = require('node:child_process');
const { tmpdir } = require('node:os');
const fs = require('node:fs');
const path = require('node:path');
const { Resvg } = require('@resvg/resvg-js');
const parameters = JSON.parse(fs.readFileSync(path.join(__dirname, 'parameters.json')));
const artwork = path.join(__dirname, 'city.svg');
let svg;
try {
  svg = fs.readFileSync(artwork, 'utf8');
} catch (error) {
  if (error.code !== 'ENOENT') throw error;
  const temporary = fs.mkdtempSync(path.join(tmpdir(), 'city-'));
  try {
    const generated = path.join(temporary, 'city.svg');
    execFileSync('python3', [path.join(__dirname, 'draw.py'), generated], { stdio: 'inherit' });
    svg = fs.readFileSync(generated, 'utf8');
  } finally {
    fs.rmSync(temporary, { recursive: true, force: true });
  }
}
let original = svg;
for (const [sourceColor, outputColor] of Object.entries(parameters.inkSubstitutions)) {
  if (!/^#[0-9a-f]{6}$/i.test(sourceColor) || !/^#[0-9a-f]{6}$/i.test(outputColor)) {
    throw new Error('Ink colors must be six-digit RGB hex values');
  }
  original = original.replaceAll(sourceColor, outputColor);
}
const image = new Resvg(original, {fitTo: {mode: 'width', value: parameters.width}});
fs.writeFileSync(process.argv[2] || 'render.png', image.render().asPng());
