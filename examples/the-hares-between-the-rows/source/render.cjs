// Preserve narrow vector joins when a knife edge passes between pixel centres.
const fs = require('node:fs');
const path = require('node:path');
const { Resvg } = require('@resvg/resvg-js');
const { PNG } = require('pngjs');
const { execFileSync } = require('node:child_process');
const { tmpdir } = require('node:os');

function joinPaperEdges(pixels, width, height) {
  const count = width * height;
  const ground = pixels.subarray(0, 3);
  // Sample the retained rim 17.7 design units in from the top and left.
  const seed = Math.round(height * 17.7 / 562.5) * width + Math.round(width * 17.7 / 1000);
  const stock = pixels.subarray(4 * seed, 4 * seed + 3);
  const delta = Array.from(stock, (v, c) => v - ground[c]);
  const contrast = delta.map(Math.abs);
  const full = Math.max(...contrast);
  if (!full) return;
  const channel = contrast.indexOf(full);
  const ink = new Uint8Array(count);
  for (let i = 0; i < count; i++) ink[i] = Math.abs(pixels[4 * i + channel] - ground[channel]);

  // Follow paths of highest coverage first, so a tip's connection back to
  // its root goes through the best-covered samples of its own cut edge.
  const head = new Int32Array(full + 1).fill(-1);
  const next = new Int32Array(count);
  const parent = new Int32Array(count).fill(-1);
  const order = new Int32Array(count);
  head[full] = seed;
  parent[seed] = seed;
  next[seed] = -1;
  let length = 0;
  function attach(i, from, available) {
    if (parent[i] >= 0 || ink[i] === 0) return;
    parent[i] = from;
    const level = Math.min(available, ink[i]);
    next[i] = head[level];
    head[level] = i;
  }
  for (let level = full; level > 0; level--) {
    while (head[level] >= 0) {
      const i = head[level];
      head[level] = next[i];
      order[length++] = i;
      if (i % width > 0) attach(i - 1, i, level);
      if (i % width < width - 1) attach(i + 1, i, level);
      if (i >= width) attach(i - width, i, level);
      if (i < count - width) attach(i + width, i, level);
    }
  }
  // If a darker sample lies just beyond a partly covered joining pixel,
  // carry its ink level back across that pixel. This preserves the flat face
  // of the paper and its four-connected silhouette at each coverage level.
  for (let j = length - 1; j > 0; j--) {
    const child = order[j];
    const p = parent[child];
    ink[p] = Math.max(ink[p], ink[child]);
  }
  for (let i = 0; i < count; i++) {
    if (ink[i] === 0) continue;
    const coverage = parent[i] >= 0 ? ink[i] / full : 0;
    for (let c = 0; c < 3; c++) pixels[4 * i + c] = Math.round(ground[c] + coverage * delta[c]);
  }
}

const artwork = path.join(__dirname, 'hares.svg');
let svg;
try {
  svg = fs.readFileSync(artwork);
} catch (error) {
  if (error.code !== 'ENOENT') throw error;
  const temporary = fs.mkdtempSync(path.join(tmpdir(), 'hares-'));
  try {
    const generated = path.join(temporary, 'hares.svg');
    execFileSync('python3', [path.join(__dirname, 'build.py'), generated], { stdio: 'inherit' });
    svg = fs.readFileSync(generated);
  } finally {
    fs.rmSync(temporary, { recursive: true, force: true });
  }
}
const rendered = new Resvg(svg, { fitTo: { mode: 'width', value: 2560 } }).render();
const data = Buffer.from(rendered.pixels);
joinPaperEdges(data, rendered.width, rendered.height);
const png = PNG.sync.write({ width: rendered.width, height: rendered.height, data }, { colorType: 2 });
fs.writeFileSync(process.argv[2] || 'rendered.png', png);
