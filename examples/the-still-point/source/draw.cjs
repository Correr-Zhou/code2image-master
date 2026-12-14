'use strict';

const p = require('./parameters.json');

const width = 1280;
const height = 720;

// Take the exterior inverse of w = z + 1/z. Each bank is the
// image of a straight line Im(w) = constant in the potential plane.
function position(u, v) {
  const [rx, ry] = p.apertureRadii;
  const a = u / rx;
  // Gradually open the narrowest cream channels at the two shoulders.
  const nearThroat = Math.exp(-(((Math.abs(u) - 2 * rx) / 82) ** 2 + (v / 18) ** 2));
  const b = (v + Math.sign(v) * 1.35 * nearThroat) / ry;
  const real = a * a - b * b - 4;
  const modulus = Math.hypot(real, 2 * a * b);
  const rootX = Math.sign(a) * Math.sqrt(Math.max(0, (modulus + real) / 2));
  const rootY = Math.sign(b) * Math.sqrt(Math.max(0, (modulus - real) / 2));
  const x = rx * (a + rootX) / 2;
  const y = ry * (b + rootY) / 2;

  // Stagger the crests, then move the full family onto the higher exit run.
  const end = Math.exp(-(((Math.abs(x) - rx) / 65) ** 2 + (y / 62) ** 2));
  const gather = Math.exp(-(((x + 10) / 400) ** 2 + (y / 485) ** 2));
  const X = x + p.shear * y * gather * (1 - 0.57 * end);
  const phase = (X - 15 - 0.51 * y) / p.riseLength;
  const Y = y - p.rise * Math.tanh(phase) - 0.022 * X;
  return [p.center[0] + X, p.center[1] + Y];
}

function pointText(point) {
  return point.map(value => Number(value.toFixed(3))).join(' ');
}

// Fit cubic Hermite segments to each calculated ribbon edge. The flatness
// test measures error against the actual field at three interior points.
function fitEdge(curve, start, stop) {
  const commands = [];
  const point = curve(start);
  function fit(lo, hi, a, b) {
    const step = 0.04;
    const factor = (hi - lo) / (6 * step);
    const beforeA = curve(lo - step), afterA = curve(lo + step);
    const beforeB = curve(hi - step), afterB = curve(hi + step);
    const c = a.map((value, i) => value + factor * (afterA[i] - beforeA[i]));
    const d = b.map((value, i) => value - factor * (afterB[i] - beforeB[i]));
    const inaccurate = [0.25, 0.5, 0.75].some(t => {
      const s = 1 - t;
      const exact = curve(lo + (hi - lo) * t);
      const errors = a.map((value, i) => s*s*s*value + 3*s*s*t*c[i] + 3*s*t*t*d[i] + t*t*t*b[i] - exact[i]);
      return Math.hypot(...errors) > 0.026;
    });
    if (inaccurate && Math.abs(hi - lo) > 0.1) {
      const mid = (lo + hi) / 2;
      const m = curve(mid);
      fit(lo, mid, a, m);
      fit(mid, hi, m, b);
      return;
    }
    commands.push('C' + pointText(c) + ' ' + pointText(d) + ' ' + pointText(b));
  }
  // Seed intervals keep the test sensitive to both localized shoulders.
  const count = 12;
  for (let i = 0; i < count; i++) {
    const lo = start + (stop - start) * i / count;
    const hi = start + (stop - start) * (i + 1) / count;
    fit(lo, hi, curve(lo), curve(hi));
  }
  return { start: pointText(point), data: commands.join('') };
}

// The determinant of the two local directions gives the normal separation
// between neighboring flow lines after projection into the picture plane.
function hairlineGain(u, v) {
  const [x0, y0] = position(u, v);
  const [xu, yu] = position(u + 0.1, v);
  const [xv, yv] = position(u, v + 0.1);
  const dx = xu - x0, dy = yu - y0;
  const normalScale = Math.abs(dx * (yv - y0) - dy * (xv - x0)) / (0.1 * Math.hypot(dx, dy));
  const compressed = Math.max(0, 1 - (normalScale / 0.85) ** 2);
  return 1 + 0.30 * compressed ** 2;
}

function ribbon(sign, level, low, high, fine = false) {
  const reach = width * 1.23;
  function edge(offset) {
    return u => {
      if (!fine) return position(u, sign * (level + offset));
      const center = level + p.hairlineOffset;
      const gain = hairlineGain(u, sign * center);
      const edgeLevel = center + (offset - p.hairlineOffset) * gain;
      return position(u, sign * edgeLevel);
    };
  }
  const top = fitEdge(edge(low), -reach, reach);
  const bottom = fitEdge(edge(high), reach, -reach);
  return 'M' + top.start + top.data + 'L' + bottom.start + bottom.data + 'Z';
}

function draw(includeHairlines = true) {
  const inks = { ultramarine: [], vermilion: [] };
  const rows = Math.ceil((height + Math.abs(p.rise)) / p.pitch);
  for (const sign of [-1, 1]) {
    for (let row = 0; row <= rows; row++) {
      const level = 1.9 + row * p.pitch;
      const y = p.center[1] + sign * level;
      const clearance = p.rise + 60;
      if (y < -clearance || y > height + clearance) continue;
      const side = sign < 0 ? 'upper' : 'lower';
      const accent = sign < 0 && row >= p.accentFirst && row < p.accentFirst + p.accentCount;
      const group = inks[accent ? 'vermilion' : 'ultramarine'];
      group.push('    <path id="' + side + '-' + row + '-band" d="' + ribbon(sign, level, 0, p.broadWidth) + '"/>');
      if (includeHairlines) {
        const half = p.hairlineWidth / 2;
        const line = ribbon(sign, level, p.hairlineOffset - half, p.hairlineOffset + half, true);
        group.push('    <path id="' + side + '-' + row + '-line" d="' + line + '"/>');
      }
    }
  }
  return [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 1280 720">',
    '  <title>' + p.title.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;') + '</title>',
    '  <rect id="paper" width="1280" height="720" fill="' + p.paper + '"/>',
    ...Object.entries(inks).flatMap(([ink, marks]) => ['  <g id="' + ink + '" fill="' + p[ink] + '">', ...marks, '  </g>']),
    '</svg>', ''
  ].join('\n');
}
if (require.main === module) process.stdout.write(draw());
module.exports = { draw };
