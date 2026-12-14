/* Wind through the jacket — original vector drawing. Coordinates are in drawing units.
   Positive z faces the camera. The ground is y=620. */
const fs = require('node:fs');
const path = require('node:path');
const {fontPath} = require('./font-assets.cjs');
const {Resvg} = require('@resvg/resvg-js');
const settings = JSON.parse(fs.readFileSync(path.join(__dirname, 'parameters.json'), 'utf8'));
const argv = process.argv.slice(2);
const out = path.resolve(argv[0] || 'final');
const fontFile = fontPath('font/PassSans.ttf');
const embeddedFont = fs.readFileSync(fontFile).toString('base64');
const W = 1280, H = 720;
let data = [], defs = [], uid = 0, state = settings.seed;

function random() {
  state = Math.imul(state, 1664525) + 1013904223 >>> 0;
  return state / 4294967296;
}

function between(a, b) {
  return a + (b - a) * random();
}

function n(v) {
  return +v.toFixed(2);
}

function group(id, draw, transform = '') {
  data.push('<g' + (id ? ' id="' + id + '"' : '') + (transform ? ' transform="' + transform + '"' : '') + '>');
  draw();
  data.push('</g>');
}

function fillPath(d, fill, opacity = 1) {
  data.push('<path d="' + d + '" fill="' + fill + '" opacity="' + n(opacity) + '"/>');
}

function ink(d, color, width = 1, opacity = 1) {
  data.push('<path d="' + d + '" fill="none" stroke="' + color + '" stroke-width="' + n(width) + '" opacity="' + n(opacity) + '" stroke-linecap="round" stroke-linejoin="round"/>');
}

function poly(points, color, opacity = 1) {
  fillPath('M' + points.map(p => p.slice(0, 2).map(n).join(' ')).join(' L') + 'Z', color, opacity);
}

function ellipse(x, y, rx, ry, fill) {
  data.push('<ellipse cx="' + n(x) + '" cy="' + n(y) + '" rx="' + n(rx) + '" ry="' + n(ry) + '" fill="' + fill + '"/>');
}

function rect(x, y, w, h, color) {
  poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], color);
}

function line(x, y, x2, y2, c, w = 1, alpha = 1) {
  ink('M' + [x, y].map(n) + ' L' + [x2, y2].map(n), c, w, alpha);
}

function clip(d, fn) {
  const id = 'cut' + ++uid;
  defs.push('<clipPath id="' + id + '"><path d="' + d + '"/></clipPath>');
  data.push('<g clip-path="url(#' + id + ')">');
  fn();
  data.push('</g>');
}

function textAt(s, x, y, size, color, weight = 400, align = 'start') {
  data.push('<text x="' + x + '" y="' + y + '" font-family="Pass Sans, Noto Sans SC, sans-serif" font-size="' + size + '" font-weight="' + weight + '" fill="' + color + '" text-anchor="' + align + '">' + s + '</text>');
}
const [yaw, tilt, scale, cx, cy] = [-0.06, 0.075, 1.12, 525, 345];
// World-space placement on the shoulder of the road. The people and shell
// stay in one coordinate system as the truck and shelter are set farther apart.
const truckOffset = 18, stationOffset = 49;

function project([x, y, z = 0]) {
  const dx = x - cx, dy = y - cy, cs = Math.cos(yaw), ss = Math.sin(yaw);
  return [643 + scale * (cs * dx - ss * z), 363 + scale * (Math.cos(tilt) * dy + Math.sin(tilt) * (ss * dx + cs * z))];
}

function plane(z, fn, id = '', x0 = 0) {
  const o = project([x0, 0, z]), x = project([x0 + 1, 0, z]), y = project([x0, 1, z]);
  group(id, fn, 'matrix(' + [x[0] - o[0], x[1] - o[1], y[0] - o[0], y[1] - o[1], ...o].map(t => +t.toFixed(6)).join(' ') + ')');
}

function face(points, c) {
  poly(points.map(project), c);
}

function edge(a, b, c, w = 1) {
  line(...project(a), ...project(b), c, w);
}

function local(x, y, sx, sy, fn, id = '') {
  group(id, fn, 'translate(' + n(x) + ' ' + n(y) + ') scale(' + n(sx) + ' ' + n(sy) + ')');
}
const steel = '#536578', ice = '#bfced4';
let giver, receiver, collarAnchor;

function setup() {
  giver = {
    x: 441,
    y: 310,
    s: 1,
    z: 0,
    mirror: 1
  };
  receiver = {
    x: 740,
    y: 310,
    s: 1.02,
    z: 10,
    mirror: -1
  };
  collarAnchor = [giver.x + 102 * giver.s, giver.y + 49 * giver.s];
}

function solveLimb(r, t, l1, l2, side) {
  const dx = t[0] - r[0], dy = t[1] - r[1], d = Math.max(0.001, Math.hypot(dx, dy)), u = [dx / d, dy / d], q = Math.min(l1 + l2 - 0.001, Math.max(Math.abs(l1 - l2) + 0.001, d)), a = (l1 * l1 - l2 * l2 + q * q) / (2 * q), h = Math.sqrt(Math.max(0, l1 * l1 - a * a)) * side;
  return [r, [r[0] + u[0] * a - u[1] * h, r[1] + u[1] * a + u[0] * h], [r[0] + u[0] * q, r[1] + u[1] * q]];
}

function bodyChains(person, give) {
  const foot = (620 - person.y) / person.s;
  if (!give) {
    const hem = deform(67, 92), hand = [(person.x - collarAnchor[0] - hem[0]) / person.s - 17, (collarAnchor[1] + hem[1] - person.y) / person.s + 2];
    return {
      farArm: solveLimb([-20, 53], [-34, 151], 54, 51, 1),
      arm: solveLimb([18, 50], hand, 54, 55, 1),
      farLeg: solveLimb([-9, 157], [-28, foot - 12], 70, 68, -1),
      leg: solveLimb([10, 151], [38, foot - 12], 74, 72, -1)
    };
  }
  return {
    farArm: solveLimb([9, 43], [64, 97], 55, 53, 1),
    arm: solveLimb([-10, 44], [97, 52], 55, 54, 1),
    farLeg: solveLimb([6, 150], [34, foot - 13], 79, 76, -1),
    leg: solveLimb([-14, 150], [-43, foot - 12], 79, 77, -1)
  };
}

function deform(x, y) {
  // Wind accelerates free fabric away from the held collar, while gravity loads the hem.
  const t = Math.min(1, Math.hypot(x * 0.0068, y * 0.009)), w = settings.wind;
  const sleeve = Math.max(0, (x - 77) / 66);
  return [
    x + w * (15 * t * t + 0.31 * y * t) - 24 * sleeve,
    y - w * (14 * t * t + 0.115 * x * t) + 5 * t * t - 6 * sleeve * sleeve
  ];
}

function clothD(d) {
  return d.replace(/(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)/g, (_, a, b) => deform(+a, +b).map(n).join(' '));
}

function coat() {
  const orange = settings.shell, shade = mix(orange, '#802d42', 0.54), burnt = mix(orange, '#712d47', 0.74), inner = mix(orange, '#442e43', 0.75), light = mix(orange, '#ffe7a6', 0.51), pale = mix(orange, '#fff1c5', 0.78);
  const coatShape = 'M0 0 Q4 -9 13 -12 Q23 -16 30 -8 L38 -2 Q46 -4 58 0 Q70 4 87 1 L105 3 Q119 4 130 -1 L142 0 L145 7 L140 17 Q126 22 110 20 L91 27 Q83 30 69 28 L60 34 Q54 48 61 63 Q67 79 72 90 Q63 93 55 101 Q44 110 32 106 L15 107 Q6 105 -1 111 Q-16 120 -25 110 Q-30 104 -27 92 Q-25 71 -17 49 Q-29 61 -43 64 L-51 55 L-51 48 Q-40 35 -35 23 Q-29 11 -18 9Z';
  plane(giver.z + 1, () => local(...collarAnchor, giver.s, giver.s, () => {
    const shape = (d, c) => fillPath(clothD(d), c);
    const draw = (d, c, w, o = 1) => ink(clothD(d), c, w, o);
    const pigment = (d, c, b, a, w, inkCol, alpha) => markerPlane(clothD(d), c, b, a, w, inkCol, alpha);
    pigment(coatShape, orange, [-55, -17, 161, 123], -30, 6.8, shade, 0.36);
    // Near sleeve hangs foreshortened; the cuff turns across the far glove.
    pigment('M-3 2 Q-18 9 -25 24 L-35 44 L-45 55 L-42 63 Q-32 61 -23 54 Q-13 43 -8 28 L2 11Z', shade, [-50, 0, 5, 64], -54, 4.4, burnt, 0.29);
    shape('M-4 3 Q-23 8 -29 17 L-35 33 L-27 26 L-17 18 L-24 33 L-29 43 Q-20 36 -12 20Z', light);
    shape('M-45 47 L-39 53 L-39 60 L-44 64 L-53 55 L-52 49Z', burnt);
    draw('M-50 50 L-43 58 M-47 49 L-41 55', orange, 1.3);
    // Neck facing, with a fabric label inside the folded standing collar.
    shape('M0 2 Q3 -12 15 -15 Q24 -19 29 -13 L37 -5 L31 4 L15 12Z', shade);
    shape('M4 1 Q9 -9 19 -11 Q25 -13 30 -8 Q28 0 17 7 L12 9Z', inner);
    draw('M4 -1 Q11 -12 23 -13 L28 -11', pale, 2.4);
    shape('M15 -8 L22 -10 L24 -6 L17 -4Z', '#d8c6a4');
    // Back lining is continuous behind the two free zipper tapes.
    pigment('M11 8 Q28 28 34 45 Q40 62 53 75 Q61 82 72 90 Q57 99 43 105 Q30 112 14 107 Q4 104 -2 112 Q-15 120 -24 110 Q-30 96 -21 76 Q-8 50 2 32Z', inner, [-34, 4, 121, 131], 45, 5.5, burnt, 0.35);
    shape('M-20 80 Q-10 57 3 45 L12 25 L16 26 Q16 48 11 64 Q2 74 -8 92 Q-13 102 -10 112 L-21 110Z', burnt);
    shape('M19 34 Q27 47 35 60 Q43 74 60 84 L70 89 L62 92 Q43 84 33 79 Q18 68 17 60Z', shade);
    // Curl of the inner hem catches the lamp as the lower right edge reaches the hand.
    pigment('M-8 107 Q-9 87 2 82 Q16 74 30 80 L53 91 Q62 94 70 89 Q62 99 49 103 Q34 111 20 106 Q4 100 -8 112Z', orange, [-16, 76, 111, 127], 18, 6, shade, 0.28);
    draw('M-8 108 Q3 100 18 104 Q35 110 48 104 Q64 99 70 91', light, 2.1);
    // Two separate front panels, one lifted onto its side in the gust.
    pigment('M0 1 L11 7 Q6 26 -2 46 Q-11 66 -19 84 Q-25 101 -17 112 Q-24 114 -28 106 Q-34 96 -28 78 L-19 48 Q-13 24 -15 15Z', orange, [-36, -2, 22, 124], -63, 4.2, shade, 0.31);
    shape('M-14 17 Q-6 25 -10 41 L-22 72 L-27 95 L-28 78 L-19 44Z', light);
    draw('M9 9 Q5 27 -3 47 Q-21 83 -21 97 Q-23 106 -17 112', inner, 2.6);
    draw('M7 9 Q1 31 -9 54 Q-21 81 -24 96', pale, 1.1);
    pigment('M13 9 Q25 11 35 8 Q51 6 62 7 L73 12 Q82 13 88 11 L99 9 L92 23 L63 32 Q55 40 57 54 L63 72 L73 89 Q54 83 41 70 Q26 54 24 38 Q22 23 13 9Z', orange, [10, 0, 144, 98], 40, 6.1, shade, 0.28);
    shape('M15 11 Q27 13 40 10 L51 10 Q40 15 33 17 L28 22Z', light);
    shape('M31 26 Q33 28 38 29 L40 42 L56 66 Q47 62 40 52 L35 50 Q28 36 31 26Z', shade);
    shape('M43 38 Q50 39 56 36 L56 50 L63 69 L71 85 L54 72 L43 55Z', light);
    shape('M33 53 L36 56 L41 69 L52 77 L47 77 Q33 67 30 57Z', burnt);
    // Free sleeve has a gathered elbow, reflective yoke stitching and a dark, open cuff.
    pigment('M43 -1 Q57 -5 70 2 L85 3 Q94 0 105 3 Q118 5 132 -1 L141 0 L143 9 L140 17 Q127 22 111 20 L96 25 L87 28 L74 27 L63 31 L53 26 L60 15Z', orange, [39, -30, 150, 38], -17, 4.6, shade, 0.31);
    shape('M46 1 Q59 -2 72 5 L85 7 L74 10 L63 8 L55 13Z', light);
    shape('M67 23 Q80 23 89 17 L104 13 L96 19 L106 17 L91 25 L78 28Z', shade);
    shape('M50 13 Q61 10 72 15 L86 14 L102 9 L124 7 L127 11 L105 13 Q86 21 72 20 L54 20Z', pale);
    draw('M49 22 Q57 18 63 20 M79 3 Q79 8 75 12 M111 5 L106 9', shade, 1.55);
    shape('M128 2 L141 -1 L146 4 L141 17 L130 19 L128 12Z', shade);
    shape('M141 0 Q148 -1 146 5 L141 17 L138 15 L140 6Z', inner);
    draw('M130 3 L131 15 M134 2 L134 13 M137 2 L137 11', light, 1.05);
    draw('M14 10 Q26 32 28 44 Q38 69 56 81 Q63 86 71 89', inner, 2.4);
    draw('M16 10 Q25 29 30 45 Q40 69 59 81 L70 87', pale, 1.1);
    // Angled pocket weld, pull tab and a few fine dry seams carry the scale.
    draw('M48 46 L55 63', burnt, 2.4);
    draw('M49 46 L56 63', pale, 0.96);
    draw('M49 46 L48 49 L49 53', inner, 1.2);
    draw('M-12 34 Q-11 40 -17 48 M-20 34 L-28 47 M19 4 L23 8 M28 3 L38 7', burnt, 1.1, 0.8);
    shape('M2 9 L7 7 L10 13 L5 15Z', inner);
    draw('M5 12 Q2 17 4 21 L6 20 L7 13', pale, 1.1);
    for (let k = 0; k < 9; k++) {
      const y = 18 + k * 5.2, x = 6 - (y - 18) * 0.42;
      draw('M' + n(x) + ' ' + n(y) + ' l1.4 .5', light, 0.8);
    }
  }, 'windbreaker'));
}

function mix(first, second, t) {
  const unpack = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16));
  return '#' + unpack(first).map((v, i) => Math.round(v * (1 - t) + unpack(second)[i] * t).toString(16).padStart(2, '0')).join('');
}
// A chisel nib travels between two points. Its unequal corners and a slightly bowed
// leading edge survive even at full print size; a second, dry pass can darken just a fold.

function chiselStroke(x, y, ex, ey, width, col, opacity = 1, bow = 0) {
  const dx = ex - x, dy = ey - y, dist = Math.hypot(dx, dy) || 1, ux = dx / dist, uy = dy / dist;
  const nx = -uy * width / 2, ny = ux * width / 2, sl = 0.48 * width;
  const f = (t, side, shift = 0) => [
    n(x + dx * t + nx * side + ux * sl * side + nx * shift),
    n(y + dy * t + ny * side + uy * sl * side + ny * shift)
  ].join(' ');
  fillPath('M' + f(0, -1) + ' Q' + f(0.52, -1, bow) + ' ' + f(1, -0.88) + ' L' + f(1, 1) + ' Q' + f(0.49, 1, bow) + ' ' + f(0, 0.94) + 'Z', col, opacity);
}

function markerPlane(d, base, box, angle, width, pigment, amount = 0.16) {
  fillPath(d, base);
  const [x0, y0, x1, y1] = box, a = angle * Math.PI / 180, u = [Math.cos(a), Math.sin(a)], v = [-u[1], u[0]];
  const mx = (x0 + x1) / 2, my = (y0 + y1) / 2, R = Math.hypot(x1 - x0, y1 - y0) * 0.56;
  clip(d, () => {
    for (let k = -R; k <= R; k += width * between(0.82, 1.13)) {
      let s = -R - between(0, width), e = R + width, px = mx + k * v[0], py = my + k * v[1];
      // Keep long landscape strokes close to the painted plane. A small
      // runout leaves their angled nib ends outside the actual silhouette.
      const pass = (start, end, nib, opacity, bow) => {
        if (x1 - x0 > 800) {
          const pad = 3 * width;
          for (const [origin, delta, lo, hi] of [[px, u[0], x0, x1], [py, u[1], y0, y1]]) {
            if (Math.abs(delta) < 1e-6) continue;
            const t0 = (lo - pad - origin) / delta, t1 = (hi + pad - origin) / delta;
            start = Math.max(start, Math.min(t0, t1));
            end = Math.min(end, Math.max(t0, t1));
          }
        }
        if (start < end)
          chiselStroke(px + start * u[0], py + start * u[1], px + end * u[0], py + end * u[1], nib, pigment, opacity, bow);
      };
      pass(s, e, width * between(1, 1.24), amount * between(0.18, 0.88), between(-0.35, 0.35));
      if (random() < 0.68) {
        s = between(-R, R * 0.3);
        e = s + between(R * 0.35, R * 1.1);
        pass(s, e, width * between(0.6, 1.12), amount * between(0.22, 0.75), between(-0.4, 0.4));
      }
    }
  });
}

function sleeve(chain, near, give) {
  const [r, j, e] = chain;
  function at(a, b, t, side) {
    const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy);
    return [n(a[0] + dx * t - dy / l * side), n(a[1] + dy * t + dx / l * side)];
  }
  const u = (t, w) => at(r, j, t, w).join(' '), v = (t, w) => at(j, e, t, w).join(' ');
  const shape = 'M' + u(-0.1, 9) + ' Q' + u(-0.28, -5) + ' ' + u(-0.09, -14) + ' Q' + u(0.1, -25) + ' ' + u(0.39, -20) + ' L' + u(0.72, -16) + ' Q' + u(0.92, -14) + ' ' + v(0.04, -13) + ' L' + v(0.24, -14) + ' L' + v(0.34, -12) + ' Q' + v(0.67, -14) + ' ' + v(0.93, -10) + ' L' + v(1.03, -10) + ' Q' + v(1.05, -2) + ' ' + v(0.99, 9) + ' Q' + v(0.77, 10) + ' ' + v(0.47, 13) + ' L' + v(0.19, 16) + ' Q' + v(-0.12, 18) + ' ' + u(0.79, 15) + ' L' + u(0.64, 17) + ' Q' + u(0.32, 14) + ' ' + u(0.12, 15) + 'Z';
  const base = give ? near ? '#577782' : '#415866' : near ? '#9a8990' : '#6e626e', sh = give ? '#293e50' : '#5d5564', lt = give ? '#9bb0ac' : '#c1aaa3';
  markerPlane(shape, base, [-75, 12, 117, 182], Math.atan2(j[1] - r[1], j[0] - r[0]) * 180 / Math.PI, 6, sh, 0.21);
  clip(shape, () => {
    fillPath('M' + u(0.04, 7) + ' Q' + u(0.38, 12) + ' ' + u(0.51, 4) + ' L' + u(0.69, -6) + ' L' + u(0.62, 5) + ' L' + u(0.81, 0) + ' L' + u(0.94, -7) + ' L' + v(0.06, 0) + ' L' + v(0.37, 8) + ' L' + v(0.62, 3) + ' L' + v(0.91, 2) + ' L' + v(1.1, 9) + ' L' + v(0.38, 18) + ' L' + v(-0.24, 25) + ' L' + u(0, 22) + 'Z', sh, 0.68);
    fillPath('M' + u(0.01, -14) + ' Q' + u(0.23, -24) + ' ' + u(0.53, -13) + ' L' + u(0.47, -8) + ' L' + u(0.28, -13) + ' L' + u(0.12, -10) + 'Z', lt, 0.62);
    {
      for (const t of [0.55, 0.68, 0.77, 0.9]) {
        ink('M' + u(t - 0.05, 9) + ' Q' + u(t, 8) + ' ' + u(t + 0.1, -1), sh, between(0.85, 2), 0.74);
      }
      ink('M' + v(0.14, -11) + ' Q' + v(0.35, -14) + ' ' + v(0.55, -10), lt, 2, 0.82);
      ink('M' + v(0.21, 10) + ' Q' + v(0.49, 6) + ' ' + v(0.79, 6), sh, 1, 0.8);
      if (give) {
        const band = (a, b, base) => fillPath('M' + u(a, -25) + ' Q' + u(a + 0.07, -1) + ' ' + u(a, 24) + ' L' + u(b, 24) + ' Q' + u(b + 0.05, 0) + ' ' + u(b, -25) + 'Z', base);
        band(0.44, 0.55, '#b3bfac');
        band(0.47, 0.5, '#dae1c6');
      } else {
        for (let t = 0.69; t < 1; t += 0.044)
          ink('M' + v(t, -11) + ' Q' + v(t + 0.07, 0) + ' ' + v(t + 0.018, 10), '#675e70', 0.85, 0.7);
      }
    }
    fillPath('M' + v(0.82, -12) + ' Q' + v(0.89, -1) + ' ' + v(0.84, 12) + ' L' + v(1.12, 11) + ' L' + v(1.12, -14) + 'Z', give ? '#344b58' : '#686571');
    ink('M' + v(0.86, -10) + ' Q' + v(0.92, 0) + ' ' + v(0.86, 10), lt, 1.3, 0.73);
  });
}

function trousers(chain, near, give) {
  const [r, j, e] = chain, col = near ? give ? '#455968' : '#48596b' : give ? '#303f51' : '#344659', shade = '#2a384b', lit = give ? '#6b7e89' : '#788491';
  const at = (a, b, t, w) => {
    let x = b[0] - a[0], y = b[1] - a[1], l = Math.hypot(x, y);
    return [n(a[0] + x * t - y * w / l), n(a[1] + y * t + x * w / l)].join(' ');
  };
  const u = (t, w) => at(r, j, t, w), v = (t, w) => at(j, e, t, w);
  const d = 'M' + u(-0.27, -18) + ' Q' + u(-0.12, -24) + ' ' + u(0.28, -23) + ' Q' + u(0.59, -19) + ' ' + u(0.76, -15) + ' L' + u(0.89, -18) + ' Q' + v(0.02, -20) + ' ' + v(0.17, -16) + ' L' + v(0.26, -13) + ' Q' + v(0.64, -13) + ' ' + v(0.84, -12) + ' L' + v(0.9, -16) + ' L' + v(0.98, -14) + ' Q' + v(1.05, 0) + ' ' + v(1, 15) + ' L' + v(0.91, 15) + ' L' + v(0.85, 12) + ' L' + v(0.38, 16) + ' Q' + v(0.1, 20) + ' ' + u(0.86, 17) + ' L' + u(0.73, 18) + ' Q' + u(0.36, 22) + ' ' + u(-0.11, 20) + 'Z';
  markerPlane(d, col, [-80, 117, 75, 312], 80, 6.2, shade, 0.2);
  clip(d, () => {
    fillPath('M' + u(-0.2, -4) + ' L' + u(0.15, 0) + ' L' + u(0.4, 12) + ' Q' + u(0.62, 17) + ' ' + u(0.76, 6) + ' L' + u(0.75, -5) + ' L' + u(0.86, 7) + ' L' + v(0.03, -5) + ' L' + v(0.09, 9) + ' Q' + v(0.4, 2) + ' ' + v(0.68, 8) + ' L' + v(0.92, 3) + ' L' + v(1, 10) + ' L' + v(0.97, 21) + ' L' + v(0.17, 25) + ' L' + u(0.58, 26) + ' L' + u(-0.25, 26) + 'Z', shade, 0.77);
    fillPath('M' + u(0.14, -18) + ' L' + u(0.37, -22) + ' L' + u(0.72, -13) + ' L' + u(0.82, -16) + ' L' + u(0.72, -8) + ' L' + u(0.56, -7) + 'Z', lit, 0.65);
    fillPath('M' + u(0.86, -17) + ' L' + u(0.96, -11) + ' L' + v(0.09, -3) + ' L' + v(0.02, -15) + 'Z', lit);
    {
      ink('M' + u(0.1, -17) + ' Q' + u(0.42, -12) + ' ' + u(0.73, -10), shade, 1.15);
      ink('M' + v(0.14, -12) + ' Q' + v(0.5, -8) + ' ' + v(0.82, -8), lit, 1.25, 0.65);
      for (const t of [0.84, 0.89, 0.93, 0.97])
        ink('M' + v(t, 13) + ' Q' + v(t + 0.04, 0) + ' ' + v(t - 0.05, -10), shade, 1.7, 0.85);
      for (let i = 0; i < 15; i++) {
        const t = between(0.76, 0.98);
        ink('M' + u(t, -between(4, 15)) + ' l' + n(between(1, 5)) + ' -1', ice, between(0.6, 1.6), between(0.25, 0.6));
      }
    }
  });
}

function bootPaint(end, give, near) {
  local(end[0], end[1], 1, 1, () => {
    const side = near ? '#34414d' : '#2a3443', bottom = '#202d3c';
    fillPath('M-12 -19 Q-4 -15 8 -18 L12 -10 L12 -4 Q16 1 22 2 Q33 3 34 10 L32 14 Q15 19 -15 15 L-16 8 L-14 4Z', side);
    fillPath('M-12 -9 Q-4 -4 5 -9 L9 -3 L7 0 L13 4 L7 8 L-12 7Z', '#536270');
    fillPath('M9 -5 Q15 -2 16 1 L24 3 Q30 4 31 8 L21 7 L10 3Z', '#747d81');
    fillPath('M-15 9 Q-5 12 9 10 Q20 12 34 8 L34 15 Q27 18 3 17 L-14 17Z', bottom);
    {
      for (let i = 0; i < 3; i++)
        line(4 - i * 1.4, -6 + i * 3.2, 11 + i * 1.2, -7 + i * 3.1, '#b2aea1', 1.25);
      for (let i = 0; i < 8; i++)
        line(-11 + i * 6.1, 14, -10 + i * 6, 16, steel, 1.5);
      fillPath('M-16 13 L-10 14 L-8 12 L-1 14 L1 16 L-16 17Z', '#bcc9c8');
      ink('M19 8 Q26 7 30 9', '#bdc6c3', 1.6);
    }
  });
}
// Both profiles are built as a sequence of neck, cranium, cheek, ear, hair and face.
// The receiver's entire profile tips toward the lower grip.

function head(give) {
  const dark = give ? '#815d5d' : '#805f63', skin = give ? '#c69679' : '#c89885', warm = give ? '#e3b38d' : '#e7b7a0', blush = give ? '#b67e6c' : '#bf877a', outline = '#514956';
  fillPath('M-15 0 Q-17 10 -18 18 L-21 26 Q-12 36 2 37 L10 23 L15 13Z', dark);
  fillPath('M-9 14 Q-3 21 8 21 L5 30 L-3 33 L-12 25Z', skin);
  const faceShape = give ? 'M-21 -19 Q-19 -36 0 -36 Q15 -36 20 -25 Q24 -19 21 -10 Q20 -4 25 2 L28 5 Q28 7 23 8 L23 10 L21 12 L23 13 Q23 16 20 17 Q20 24 13 25 Q4 27 -4 22 L-12 16 Q-22 10 -22 -2Z' : 'M-20 -22 Q-15 -36 2 -34 Q19 -32 21 -19 L20 -9 Q20 -2 25 3 L26 6 L21 8 Q21 10 20 11 L22 13 Q22 15 19 16 Q18 24 10 24 Q0 25 -8 18 Q-21 9 -23 -3Z';
  markerPlane(faceShape, skin, [-24, -37, 28, 28], 64, 4.2, dark, 0.18);
  clip(faceShape, () => {
    fillPath('M-23 -23 Q-4 -30 11 -21 Q22 -18 22 -9 L16 -12 Q11 -15 6 -11 L3 -7 L-2 -4 L-4 3 L-1 11 L-8 14 Q-17 9 -23 4Z', dark, 0.72);
    fillPath('M8 -19 Q15 -22 21 -17 L20 -11 L14 -13 L7 -12Z', warm);
    fillPath('M10 -3 Q14 -5 18 -2 L16 2 L8 5 L2 9 L0 6Z', blush);
    fillPath('M4 6 Q8 2 16 1 L14 4 L9 7 L4 10Z', warm, 0.88);
    fillPath('M20 -8 Q19 -1 26 4 L26 6 L22 6 L18 1Z', warm);
    fillPath('M-15 7 Q-4 12 3 16 Q11 22 22 15 L21 21 Q14 28 3 25 L-9 18Z', dark, 0.62);
    fillPath('M10 19 Q16 20 20 16 L19 21 L14 22Z', warm, 0.65);
    if (give) {
      for (let i = 0; i < 34; i++) {
        let x = between(-10, 17), y = between(12 + Math.max(0, x / 9), 24);
        line(x, y, x + 0.8, y - 1.45, '#6a595d', 0.72, between(0.4, 0.8));
      }
    } else {
      ink('M0 3 Q4 5 10 4', dark, 0.82, 0.56);
      ink('M1 6 Q5 7 8 6', dark, 0.65, 0.55);
    }
  });
  fillPath('M-9 -5 Q-14 -11 -17 -4 Q-19 1 -12 9 Q-7 11 -5 6 L-6 0Z', blush);
  ink('M-14 -4 Q-8 -7 -8 1 L-11 3 Q-9 5 -10 6', dark, 1.1);
  ink('M-15 -5 Q-13 -8 -10 -7', warm, 1.4);
  // Relaxed eyelid and under-eye plane; a reserved nick of paper in the lower lid.
  fillPath(give ? 'M7 -9 Q12 -12 18 -10 L20 -8 L14 -8 L9 -7Z' : 'M6 -9 Q12 -12 19 -10 L19 -8 L13 -8 L9 -7Z', outline);
  if (give) {
    fillPath('M9 -4.6 Q13 -6.3 18.7 -3.6 Q16 -1.6 12.8 -2.7Z', '#d0ad92');
    ink('M9 -4.6 Q13 -6.1 18.7 -3.6', outline, 1.28);
  } else
    ink('M9 -4 Q14 -2 19 -4', outline, 1.48);
  ellipse(16, -3.3, 1.1, 1.12, '#373d46');
  ink('M11 -.4 Q15 .8 18 -.6', dark, 0.81);
  ink('M20 6 Q22 4.8 24 6', dark, 1.02);
  ink(give ? 'M14 12 Q18 12 22 11.5' : 'M13 12.6 Q18 11 21 12.1', outline, 1.13);
  line(16, 14.6, 19.6, 14.1, warm, 1.12);
  if (give) {
    fillPath('M-21 -13 Q-15 -23 -5 -18 L0 -13 L-4 -5 L-8 -7 L-10 -2 L-13 -9 L-18 -9 L-17 -1 L-22 -5Z', '#585960');
    for (let i = 0; i < 6; i++)
      line(-19 + i * 2, -15, -21 + i * 2, -7, '#a6aaa3', 1.1, 0.8);
    const cap = 'M-27 -16 Q-25 -25 -23 -33 Q-19 -40 -10 -43 Q0 -48 8 -43 Q20 -43 22 -32 Q24 -27 24 -20 L16 -19 L4 -16 L-9 -10 L-20 -5 L-26 -9Z';
    markerPlane(cap, '#344956', [-27, -46, 25, -5], -64, 4.2, '#1d3041', 0.28);
    fillPath('M-23 -29 Q-19 -41 -9 -41 L-5 -39 L2 -43 L10 -40 L3 -39 L-5 -32 L-14 -26Z', '#567082');
    fillPath('M-25 -19 Q-13 -23 -4 -26 Q12 -31 23 -29 L25 -19 Q14 -19 0 -15 Q-9 -13 -21 -6 L-26 -9Z', '#657986');
    clip('M-25 -19 Q-12 -23 -3 -26 Q11 -31 23 -29 L25 -19 Q4 -17 -21 -6 L-26 -9Z', () => {
      for (let x = -27; x < 28; x += 2.5)
        line(x, -30, x + 2.6, -5, '#3b5262', 1.02, 0.8);
    });
    ink('M-23 -8 Q-4 -18 18 -20', '#9baba9', 1.35, 0.82);
    fillPath('M10 -28 L19 -29 L20 -23 L11 -22Z', '#b7ae92');
    line(12, -25, 17, -26, '#646f73', 0.7);
  } else {
    const hair = 'M-21 -4 Q-27 -10 -24 -18 L-31 -19 Q-25 -21 -22 -24 L-30 -27 L-23 -29 Q-21 -37 -12 -36 L-16 -42 Q-8 -39 -4 -43 Q3 -42 6 -39 Q19 -40 23 -31 L27 -26 Q20 -24 19 -20 Q15 -18 10 -17 L13 -22 Q7 -21 5 -13 L1 -8 L-1 -16 Q-5 -14 -7 -7 L-10 -8 L-15 0 L-15 8 L-20 4Z';
    markerPlane(hair, '#303a4a', [-32, -44, 28, 12], -29, 3.3, '#202939', 0.31);
    fillPath('M-23 -28 Q-11 -36 0 -35 Q11 -38 18 -31 Q9 -33 1 -30 L-14 -24 L-8 -29Z', '#535b6a');
    for (const [x, y, l] of [[-21, -24, 16], [-11, -33, 16], [-5, -30, 17], [5, -25, 14], [-27, -22, 11], [-19, -10, 8]])
      ink('M' + x + ' ' + y + ' q' + n(l * 0.5) + ' -5 ' + l + ' -4', '#69717a', 1.1, 0.8);
  }
}

function torso(give) {
  if (give) {
    const d = 'M-19 18 Q-31 18 -37 32 Q-44 43 -42 65 L-39 87 Q-41 105 -45 124 L-44 135 L-48 144 L-45 151 Q-27 159 -12 157 Q8 160 23 151 L27 146 L21 131 Q17 111 23 89 L30 63 Q29 44 16 30 L5 22Z';
    markerPlane(d, '#486774', [-49, 18, 32, 161], 82, 7, '#293d50', 0.27);
    fillPath('M-42 65 L-30 70 L-30 97 L-34 118 L-27 107 L-32 132 L-28 147 L-44 148 L-43 134 L-47 142 L-43 119 L-40 87Z', '#334d5d');
    fillPath('M-13 34 Q-1 40 7 64 L9 94 L4 137 L12 147 L21 145 L16 125 L23 86 L23 54 L10 30Z', '#66818a');
    fillPath('M-40 70 Q-18 81 22 70 L20 78 Q-12 89 -39 78Z', '#b2bdac');
    fillPath('M-39 72 Q-16 82 21 72 L20 74 Q-13 84 -39 75Z', '#e2ddbe');
    fillPath('M-37 108 L-15 114 L-18 138 Q-26 141 -39 135Z', '#3a5564');
    fillPath('M-39 108 L-13 113 L-15 119 L-37 116Z', '#73909a');
    ink('M-38 119 L-36 134 Q-27 138 -20 136', '#91a4a7', 0.9, 0.8);
    ink('M10 54 Q14 75 8 105 Q6 127 12 146', '#324955', 2.3);
    for (let i = 0; i < 11; i++)
      line(10 + Math.sin(i * 0.6) * 2.1, 82 + i * 5.7, 11.9 + Math.sin(i * 0.6) * 2.1, 82 + i * 5.7, '#b3b9a9', 0.8);
    fillPath('M-45 143 Q-16 153 23 140 L26 149 Q-2 161 -44 152Z', '#354d5b');
    ink('M-43 148 Q-9 157 20 145', '#7b9094', 1.3);
    // Radio casing at belt with coiled lead.
    fillPath('M-44 114 L-34 115 L-33 139 L-45 137Z', '#2b3e4a');
    line(-43, 115, -44, 102, '#293e4a', 2.1);
    for (let i = 0; i < 4; i++)
      line(-41, 121 + i * 3, -36, 121 + i * 3, '#75878b', 0.85);
  } else {
    const top = 'M-2 24 Q-21 25 -30 42 Q-36 53 -36 73 L-32 102 L-34 141 L-30 150 Q-7 159 25 149 L30 134 L29 113 L38 85 Q45 65 39 48 L32 35 L18 29Z';
    markerPlane(top, '#897f8a', [-36, 22, 44, 158], 72, 5.8, '#594f66', 0.26);
    fillPath('M-30 46 Q-25 53 -26 71 L-23 94 L-29 102 L-35 93 L-35 66Z', '#716774');
    fillPath('M11 36 L25 40 Q35 49 35 63 L26 79 L22 62Z', '#aca0a2');
    // Canvas bib, independent buckles and a creased utility pocket.
    fillPath('M-23 33 Q-16 31 -12 32 L-5 72 L19 77 L26 43 L32 49 L28 87 L29 105 L24 134 L28 150 Q1 160 -32 149 L-34 135 L-29 99 L-16 84Z', '#425866');
    fillPath('M-19 34 L-15 34 L-9 72 L-13 73Z', '#839295');
    fillPath('M-18 68 L-7 66 L-5 75 L-16 77Z', '#b6b7a6');
    fillPath('M-15 69 L-9 69 L-9 73 L-15 73Z', '#4e5a60');
    fillPath('M-11 82 L17 86 L14 105 L-1 113 L-13 102Z', '#536c78');
    ink('M-10 85 L13 89 L12 104 L-1 110 L-11 101', '#8c9a9b', 0.95);
    fillPath('M-31 128 Q-5 137 26 127 L25 136 Q-6 145 -33 137Z', '#324651');
    fillPath('M-28 130 L-5 134 L-6 140 L-29 137Z', '#866e60');
    rect(-8, 133, 7, 6, '#b6a387');
    fillPath('M-30 137 L-12 142 L-12 155 L-23 164 L-34 155Z', '#72675e');
    ink('M-31 141 L-16 145 L-17 154 L-23 159', '#b4a18b', 1.1);
    for (let k = 0; k < 2; k++) {
      line(-28 + k * 5, 144, -25 + k * 5, 127, '#b2b6ad', 2.7);
      line(-25 + k * 5, 127, -24 + k * 5, 122, '#8a7262', 3.5);
    }
  }
}

function collar(give) {
  if (give) {
    fillPath('M-22 15 Q-12 22 2 25 L11 21 L17 28 L10 42 L1 34 Q-15 34 -30 27Z', '#304958');
    fillPath('M-21 16 L-10 23 L1 26 L-3 31 L-17 27 L-26 23Z', '#729098');
    ink('M-24 19 Q-13 25 -4 26', '#9faeaa', 1.4);
  } else {
    fillPath('M-1 25 Q12 34 22 34 L31 29 L37 35 L32 45 Q10 46 -2 34Z', '#535463');
    fillPath('M0 27 Q14 36 31 33 L29 36 Q12 39 1 32Z', '#a39998');
    for (let x = 3; x < 30; x += 3.3)
      line(x, 33 + Math.sin(x * 0.11) * 3, x - 1.4, 39 + Math.sin(x * 0.11) * 3, '#726d79', 1);
  }
}

function hands(chain, give, far) {
  const [x, y] = chain[2];
  local(x, y, 1, 1, () => {
    if (give) {
      fillPath('M-6 -6 Q-1 -9 4 -9 L10 -14 Q14 -16 17 -13 L22 -10 L21 -7 L16 -8 L12 -7 L9 -4 Q16 -9 19 -7 Q22 -5 18 -2 L15 0 Q14 4 9 6 L1 8 L-5 5Z', '#776f64');
      fillPath('M-4 -5 Q1 -9 6 -8 L12 -13 L16 -12 L19 -9 L12 -10 L7 -4 L2 0 L-4 1Z', '#b7a78d');
      fillPath('M3 2 Q8 -1 13 -5 Q17 -8 19 -6 L16 -3 L10 2 L6 4Z', '#c3b095');
      ink('M9 4 L15 0 M12 4 L17 1', '#4b5251', 1);
      ink('M-2 -5 Q0 0 -2 5', '#4b5656', 1.3);
    } else if (!far) {
      fillPath('M-4 -7 Q2 -7 5 -5 Q11 -5 16 -12 Q19 -14 21 -12 Q22 -11 19 -7 L15 -3 Q20 -4 26 -7 Q29 -8 30 -6 L27 -3 L23 0 Q18 3 13 5 Q8 8 2 7 L-6 6Z', '#b27e6d');
      fillPath('M-3 -6 Q2 -7 7 -4 Q12 -7 17 -12 L20 -12 Q22 -11 18 -7 L14 -2 L7 2 L1 1Z', '#e5b49a');
      fillPath('M9 4 Q16 1 22 -3 L28 -6 L27 -3 L18 3 L12 6Z', '#dca990');
      ink('M5 0 Q10 1 14 -3 M13 4 L22 -1', '#9c6f64', 0.86);
      line(17, -10, 19, -12, '#eed1b7', 0.95);
    } else {
      // Ring spanner hangs from the relaxed far hand. Its shaft passes behind the fingers.
      group('', () => {
        fillPath('M-2 6 L3 6 L2 37 Q8 41 6 47 L2 51 L-4 50 L-8 45 L-7 39 L-2 36Z', '#88999e');
        fillPath('M-3 41 L1 40 L3 43 L1 46 L-3 46 L-5 43Z', '#3b5060');
        line(0, 18, -1, 36, '#ccccc0', 1.4);
      }, 'rotate(-10)');
      fillPath('M-7 -6 Q-1 -4 6 -7 L10 -1 L11 5 Q10 9 7 12 L5 17 Q2 19 -1 16 L-4 13 Q-7 12 -8 8Z', '#aa7d6e');
      fillPath('M-5 -4 L3 -5 L7 -1 L6 6 L2 10 L-2 10 L0 4 L-6 3Z', '#d5a58d');
      ink('M7 5 L4 12 M3 9 L1 15 M-1 9 L-3 13', '#835e57', 1.1);
    }
  });
}

function worker(p, give, part = 'body') {
  const c = bodyChains(p, give);
  plane(p.z + (part === 'hands' ? 2 : 0), () => local(p.x, p.y, p.s * p.mirror, p.s, () => {
    if (part === 'hands') {
      hands(c.farArm, give, true);
      hands(c.arm, give, false);
      return;
    }
    for (const [ch, near] of [[c.farLeg, false], [c.leg, true]]) {
      trousers(ch, near, give);
      bootPaint(ch[2], give, near);
    }
    sleeve(c.farArm, false, give);
    torso(give);
    if (give) {
      group('', () => head(true), 'rotate(4)');
    } else {
      group('', () => head(false), 'translate(19 11) rotate(12)');
    }
    collar(give);
    sleeve(c.arm, true, give);
  }, give ? 'giver-' + part : 'receiver-' + part));
}
// Ridge stations are irregularly sampled along the crest, so snow planes, spurs
// and the small wind-stripped rock exposures grow from the same slope.

function ridgeKnots(knots, step, amplitude) {
  let a = [];
  for (let i = 1; i < knots.length; i++) {
    const [x0, y0] = knots[i - 1], [x1, y1] = knots[i], cnt = Math.max(1, Math.ceil((x1 - x0) / step));
    for (let j = 0; j < cnt; j++) {
      const t = j / cnt;
      a.push([x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + (j ? between(-amplitude, amplitude) : 0)]);
    }
  }
  a.push(knots.at(-1));
  return a;
}

function polygonD(points) {
  return 'M' + points.map(q => q.map(n).join(' ')).join(' L') + 'Z';
}

function mountains() {
  const sky = 'M-5 -5H1285V365H-5Z';
  markerPlane(sky, settings.sky, [0, 0, W, 365], -8, 24, '#151d3b', 0.28);
  for (let k = 0; k < 56; k++) {
    let x = between(-260, W), y = between(63, 250), l = between(100, 420);
    chiselStroke(x, y, x + l, y - l * between(0.06, 0.13), between(3, 15), '#76809a', between(0.045, 0.12), between(-0.9, 0.9));
  }
  for (let i = 0; i < 103; i++) {
    let x = between(0, W), y = between(0, 175), r = between(0.35, 1.05);
    ellipse(x, y, r, r * 0.8, mix(settings.sky, '#dce2da', between(0.25, 0.7)));
  }
  const peaks = [
    [-32, 177], [9, 158], [24, 160], [47, 142], [68, 161],
    [93, 169], [132, 198], [158, 188], [178, 166], [210, 157],
    [244, 123], [259, 128], [286, 99], [298, 108], [318, 89],
    [339, 114], [355, 124], [365, 121], [405, 149], [441, 138],
    [470, 158], [514, 169], [558, 197], [602, 211], [655, 199],
    [688, 181], [731, 178], [766, 151], [797, 147], [833, 111],
    [846, 115], [869, 86], [878, 86], [895, 65], [912, 92],
    [928, 101], [944, 122], [975, 136], [1008, 166], [1041, 161],
    [1082, 187], [1126, 158], [1140, 163], [1167, 134], [1181, 140],
    [1203, 120], [1217, 128], [1246, 139], [1274, 159], [1312, 169]
  ];
  const chain = ridgeKnots(peaks, 5.4, 2.25), shape = polygonD([...chain, [1312, 379], [-32, 379]]);
  markerPlane(shape, '#728195', [0, 60, W, 379], -41, 11, '#495b75', 0.25);
  clip(shape, () => {
    for (let i = 0; i < peaks.length - 1; i++) {
      const [x, y] = peaks[i], [xx, yy] = peaks[i + 1];
      if (xx < x)
        continue;
      // West-facing facets collect bluish station-night skylight.
      const rising = yy < y;
      const low = rising ? between(28, 65) : between(19, 44), off = between(20, 65);
      let v = ridgeKnots([[x, y], [xx, yy]], 4, 1.6);
      const px = xx - off * 0.58, py = yy + low * 0.62;
      const d = polygonD([
        ...v,
        [xx - off * 0.25, yy + low * 0.33],
        [px + 4, py - 2],
        [px - 2, py + 6],
        [xx - off, yy + low],
        [x - off * 0.78, y + low + between(-6, 5)]
      ]);
      markerPlane(d, rising ? i % 3 ? '#a6b6c3' : '#95a6b9' : i % 2 ? '#586982' : '#65738b', [x - off, y - 10, xx + 8, Math.max(y, yy) + low], -48, 6, rising ? '#72839c' : '#3f506b', 0.24);
      for (let k = 0; k < 7; k++) {
        const t = random(), sx = x + (xx - x) * t, sy = y + (yy - y) * t + between(3, 36), l = between(5, 26);
        chiselStroke(sx, sy, sx - l, sy + l * between(0.75, 1.3), between(0.8, 3.3), rising ? '#566e87' : '#a3b0bf', between(0.36, 0.73));
      }
    }
    for (let i = 0; i < 97; i++) {
      let x = between(0, W), y = between(144, 262);
      chiselStroke(x, y, x - between(14, 85), y + between(5, 18), between(2, 9), '#53657e', between(0.26, 0.7));
    }
  });
  const lower = ridgeKnots([
    [-24, 221], [44, 211], [91, 201], [132, 223], [181, 235],
    [228, 220], [270, 225], [329, 205], [384, 193], [424, 197],
    [463, 178], [486, 171], [530, 200], [588, 215], [639, 231],
    [700, 218], [753, 223], [807, 208], [849, 202], [899, 182],
    [951, 200], [1003, 178], [1044, 190], [1111, 195], [1173, 174],
    [1219, 180], [1260, 189], [1309, 178]
  ], 9, 1.6);
  const d2 = polygonD([...lower, [1309, 391], [-24, 391]]);
  markerPlane(d2, '#43556b', [0, 165, W, 391], -13, 10, '#293e5a', 0.24);
  clip(d2, () => {
    for (let k = 0; k < 137; k++) {
      const x = between(-90, W), y = between(174, 332), l = between(16, 95);
      chiselStroke(x, y, x + l, y - l * between(0.06, 0.31), between(1.3, 6.5), '#8a9caa', between(0.09, 0.34), between(-0.75, 0.6));
    }
  });
  const lineKnots = [
    [-20, 303], [42, 286], [102, 280], [158, 291], [211, 273],
    [272, 278], [344, 299], [418, 283], [491, 257], [559, 252],
    [635, 246], [696, 252], [751, 274], [812, 285], [875, 266],
    [946, 255], [1002, 233], [1069, 238], [1130, 221], [1190, 217],
    [1264, 203], [1310, 211]
  ];
  const front = ridgeKnots(lineKnots, 6, 1.8);
  function ht(x) {
    let i = front.findIndex(q => q[0] >= x);
    if (i <= 0)
      return front[0][1];
    const [a, b] = [front[i - 1], front[i]];
    return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]);
  }
  markerPlane(polygonD([...front, [1310, 409], [-20, 409]]), '#536678', [0, 200, W, 409], -12, 11, '#344c63', 0.27);
  function fir(x, y, h, col) {
    const lean = h * between(0.03, 0.19), a = [[x + lean, y - h]];
    const tiers = Math.round(between(4, 7));
    for (let k = 1; k <= tiers; k++) {
      const t = k / tiers, w = h * t * between(0.115, 0.21);
      a.push([x + lean * (1 - t) - w * 0.52, y - h + h * t - h * 0.08], [x + lean * (1 - t) - w, y - h + h * t + between(-0.6, 0.6)], [x + lean * (1 - t) - w * 0.54, y - h + h * t - 0.7]);
    }
    a.push([x - 0.5, y + 2], [x + 1.6, y + 4]);
    for (let k = tiers; k > 0; k--) {
      const t = k / tiers, w = h * t * between(0.13, 0.24);
      a.push([x + lean * (1 - t) + w, y - h + h * t - 1], [x + lean * (1 - t) + w * 0.3, y - h + h * t - h * 0.125]);
    }
    poly(a, col);
  }
  for (const [lo, hi, min, max] of [[-18, 121, 7, 16], [151, 288, 4, 13], [356, 593, 4, 10], [704, 936, 4, 12], [961, 1298, 8, 23]]) {
    for (let x = lo; x < hi;) {
      fir(x, ht(x) + between(2, 6), between(min, max), mix('#4e6376', '#344b62', random() * 0.7));
      x += between(2.1, 5.5);
    }
  }
  fillPath('M-28 371 Q98 337 190 330 Q278 313 353 321 T518 312 Q597 304 645 286 Q680 273 721 283 L734 288 Q688 282 656 292 Q618 311 577 322 L501 345 Q248 346 -28 393Z', '#8595a2');
  fillPath('M754 334 Q855 292 931 291 Q1025 294 1088 265 Q1179 235 1300 231 L1300 305 Q1076 307 922 342Z', '#728892');
  for (let k = 0; k < 5; k++) {
    const x = 469 + k * 30 + between(-7, 6), y = 321 - k * 4;
    line(x, y - 4, x + 2, y + 7, '#46586a', 1.6);
  }
  for (const [x, y] of [[608, 299], [613, 298], [663, 285]])
    chiselStroke(x, y, x + 2.4, y - 0.3, 1.35, '#dcc4a3', 0.84);
}

function ground() {
  const bank = 'M-24 385 Q111 358 223 344 Q357 321 468 338 Q584 354 690 320 Q797 294 860 311 Q942 331 1095 302 Q1185 282 1304 275 V742 H-24Z';
  markerPlane(bank, '#7e8fa0', [-24, 275, 1304, 742], -9, 13, '#4c617b', 0.24);
  // A windward cut bank with exposed layers of compacted road snow.
  fillPath('M-25 403 Q159 356 317 349 Q425 342 499 352 Q576 359 660 333 Q706 317 750 315 Q698 325 657 344 Q578 368 510 367 Q379 361 309 374 Q150 389 -25 423Z', '#a3b3bc');
  const road = 'M-25 442 Q151 402 295 385 Q385 373 455 377 Q562 386 679 355 Q804 326 906 326 Q1121 302 1304 282 V448 Q1106 457 940 495 Q839 518 737 557 Q488 639 121 661 L-25 676Z';
  markerPlane(road, '#5d7082', [-25, 282, 1304, 676], -12, 15, '#344b64', 0.23);
  clip(road, () => {
    for (let k = 0; k < 223; k++) {
      let x = between(-160, W), y = between(295, 683), l = between(12, 122);
      chiselStroke(x, y, x + l, y - l * between(0.1, 0.24), between(0.75, 6), '#bac5c7', between(0.07, 0.32), between(-0.5, 0.5));
    }
  });
  const outer = 'M-35 745 Q77 708 180 654 Q273 603 367 582 Q489 552 639 524 Q774 491 882 459 Q1062 410 1304 415 V743 H-35Z';
  markerPlane(outer, '#91a5b1', [-35, 400, 1304, 745], -13, 12, '#657f94', 0.23);
  const lightSnow = 'M-35 755 Q96 735 235 689 Q309 660 397 648 Q533 628 660 581 Q839 523 965 490 Q1120 447 1304 452 V746 H-35Z';
  markerPlane(lightSnow, '#c5d1cf', [-35, 445, 1304, 755], -13, 10, '#90a6ae', 0.19);
  for (let k = 0; k < 204; k++) {
    const y = between(455, 744), x = between(-150, 1300), l = between(7, 141);
    chiselStroke(x, y, x + l, y - l * 0.17, between(0.85, 6.6), random() < 0.56 ? '#e2e3d5' : '#52768a', between(0.08, 0.36), between(-0.5, 0.5));
  }
  // Discrete tread blocks follow two curved wheel tracks as they run off the road.
  for (let lane = 0; lane < 2; lane++)
    for (let i = 0; i < 54; i++) {
      const x = -27 + i * 11.6, run = x - 160;
      const y = 648 + lane * 13 - 0.23 * run - 0.00022 * run * run;
      const a = between(0.16, 0.43);
      chiselStroke(x, y, x + 8, y - 4.7, between(2, 3.7), '#425c71', a);
      if (i % 5 !== 2)
        chiselStroke(x + 4, y + 4.2, x + 10, y + 0.5, 2.5, '#456276', a);
    }
  for (const [x, y, r, s] of [
      [240, 561, -21, 0.65],
      [258, 576, 11, 0.68],
      [296, 584, -12, 0.77],
      [309, 609, 15, 0.84],
      [378, 621, -4, 0.82],
      [448, 619, 18, 0.8],
      [480, 629, -7, 0.85],
      [559, 611, 16, 0.76],
      [613, 626, -12, 0.79]
    ]) {
    group('', () => {
      fillPath('M-13 2 Q-17 -2 -9 -5 L7 -6 Q15 -5 14 -2 L7 1 L3 1 L0 4 L-9 6Z', '#8599a6');
      chiselStroke(-11, 5, 6, 0, 2, '#eff0de', 0.7);
      for (let i = 0; i < 4; i++)
        line(-8 + i * 4, 1, -7 + i * 4, -2, '#6c8393', 1.3, 0.67);
    }, 'translate(' + (x + 149) + ' ' + (y + 13) + ') rotate(' + r + ') scale(' + s + ')');
  }
}
const light = [819 + stationOffset, 115, -205];

function shadow(p, give) {
  const foot = 620, c = bodyChains(p, give);
  const cast = (x, y) => {
    const k = (foot - light[1]) / (y - light[1]);
    return project([light[0] + (x - light[0]) * k, foot, light[2] + (p.z - light[2]) * k]);
  };
  const world = pt => [p.x + pt[0] * p.mirror * p.s, p.y + pt[1] * p.s];
  const tip = cast(p.x, p.y - 12);
  for (const chain of [c.leg, c.farLeg]) {
    const f = project([...world(chain[2]).slice(0, 1), 620, p.z]);
    poly([[f[0] - 12, f[1]], [f[0] + 16, f[1] + 1], [tip[0] + 30, tip[1] + 2], [tip[0] - 14, tip[1] - 2]], '#8197a3', 0.6);
  }
}

function truck() {
  const z0 = -175, pt = (x, y, z) => [truckOffset + x, y, z0 + z];
  const f = (arr, c) => face(arr.map(q => pt(...q)), c);
  const p = (z, fn) => plane(z0 + z, fn, '', truckOffset);
  // Contact and soft spray beneath both wheels ground the parked mass in the road.
  p(0, () => {
    fillPath('M-155 563 Q-68 558 33 548 Q121 537 230 549 L310 547 Q298 563 216 579 Q67 580 -142 597Z', '#4a5c70');
    fillPath('M167 577 Q189 565 225 563 L281 563 Q258 573 222 578 L163 582Z', '#344b60');
  });
  p(-12, () => {
    fillPath('M-201 454 L283 441 L297 490 L273 518 L-209 516Z', '#2e4051');
    rect(-160, 481, 449, 13, '#1e303e');
    rect(71, 463, 47, 40, '#53626b');
    rect(78, 471, 33, 6, '#899497');
  });
  f([[116, 311, 0], [124, 301, -133], [246, 294, -133], [255, 306, 0]], '#adb8bd');
  f([[251, 310, 0], [246, 294, -133], [287, 379, -133], [293, 392, 0]], '#526878');
  f([[256, 320, 0], [251, 309, -133], [280, 374, -133], [286, 384, 0]], '#8a9da6');
  f([[292, 394, 0], [287, 379, -133], [310, 398, -134], [312, 485, -133], [306, 495, 0]], '#556779');
  p(0, () => {
    const coal = '#2d3e4b', salt = '#b4c3c6';
    const hopper = 'M-222 334 L91 334 L64 442 L-195 450Z';
    markerPlane(hopper, '#718392', [-222, 332, 93, 451], -71, 9, '#42586c', 0.23);
    clip(hopper, () => {
      for (let i = 0; i < 48; i++) {
        const x = between(-222, 93), y = between(346, 446);
        chiselStroke(x, y, x - between(1, 5), y + between(3, 18), between(0.7, 2.3), '#c1cdcc', between(0.18, 0.57));
      }
    });
    for (let x = -163; x < 90; x += 42) {
      fillPath('M' + x + ' 340 l9 -1 -18 92 -8 5Z', '#4c6072');
      line(x + 9, 340, x - 7, 421, '#9eafb6', 2);
    }
    fillPath('M-200 337 Q-120 328 -71 333 Q-13 324 49 330 L91 327 L93 339 L-207 347Z', '#bbc9c9');
    fillPath('M-201 443 L93 435 L93 475 L-205 485Z', '#4b5d6c');
    fillPath('M-196 446 L81 437 L75 442 L-195 451Z', '#95a4aa');
    for (let x = -151; x < 68; x += 42) {
      const y = 457 - (x + 151) * 0.03;
      line(x, y, x + 19, y - 0.55, '#8b9b9e', 2.2);
      ellipse(x + 26, y - 0.8, 1.7, 1.5, '#293d4c');
    }
    const cs = 'M110 320 Q110 311 124 308 L240 303 Q252 302 258 314 L290 386 L304 400 L307 476 Q307 488 295 492 L277 497 L254 471 Q232 446 203 454 Q177 460 162 493 L112 499 L100 478 L105 395Z';
    markerPlane(cs, '#9d7669', [99, 302, 310, 500], -7, 9, '#635867', 0.27);
    clip(cs, () => {
      fillPath('M258 379 L294 383 L307 407 L306 429 L271 428Z', '#b48c72');
      fillPath('M100 417 L301 402 L305 416 L97 435Z', '#c8bb9e');
      fillPath('M103 459 L304 443 L311 469 L277 484 L242 454 L170 474 L158 499 L105 502Z', '#6d7680');
      for (let k = 0; k < 40; k++) {
        let x = between(105, 312), y = between(386, 494);
        chiselStroke(x, y, x + between(2, 16), y - between(0, 2), between(0.65, 2.5), '#e1d0b5', between(0.22, 0.58));
      }
    });
    fillPath('M117 325 Q116 318 128 316 L230 312 L255 381 L249 438 Q198 429 175 453 L157 478 L114 480 L110 452Z', '#293d4b');
    // Recess between the opened door and the seat.
    fillPath('M124 328 L195 322 L196 368 L118 380Z', '#6a808c');
    fillPath('M124 340 L179 331 L190 333 L118 361Z', '#a6b4b8');
    fillPath('M119 373 Q126 365 137 371 L146 399 L166 405 L163 424 L120 426Z', '#53616a');
    fillPath('M116 428 L152 427 L152 455 L112 464Z', '#1b2c39');
    line(118, 316, 112, 461, '#bac1b7', 2);
    // The door's hinged edge remains on the cab; the near free edge exposes its thickness.
    const door = 'M151 322 Q153 314 160 314 L237 308 Q244 309 249 322 L273 384 L269 445 L252 447 Q229 432 207 445 Q184 454 173 473 L149 475 L146 449Z';
    markerPlane(door, '#aa8070', [144, 307, 274, 476], -10, 8, '#775d65', 0.2);
    fillPath('M159 324 L235 317 L260 377 L154 390Z', '#304451');
    const window = 'M164 329 L232 323 L254 373 L159 383Z';
    markerPlane(window, '#718895', [155, 322, 255, 384], -25, 7, '#41596a', 0.23);
    clip(window, () => {
      fillPath('M151 370 L238 331 L245 345 L156 382Z', '#acb9bc');
      fillPath('M184 380 L252 349 L253 358 L201 377Z', '#8fa2ac');
      for (let i = 0; i < 17; i++) {
        let x = between(154, 253), y = between(321, 380);
        chiselStroke(x, y, x + between(2, 11), y - between(0, 2), between(0.5, 2.3), '#d9ddd2', between(0.25, 0.83));
      }
    });
    fillPath('M148 397 L269 385 L268 399 L148 412Z', '#d5c6a8');
    line(148, 416, 145, 468, '#5d5c65', 3);
    fillPath('M147 475 L175 472 L179 464 L175 477 L148 482Z', '#394954');
    rect(157, 417, 24, 7, '#3d4c54');
    line(160, 417, 177, 416, '#d5ccb6', 1.6);
    textAt('07', 216, 428, 22, '#d6c7aa', 700, 'middle');
    for (const y of [416, 422, 428, 434])
      line(281, y, 300, y - 1, '#404e58', 1.8);
    fillPath('M290 389 Q297 386 306 386 L307 397 L290 400Z', '#384751');
    fillPath('M292 390 L306 389 L305 395 L292 397Z', '#e3cf9e');
    fillPath('M100 473 L153 465 L160 469 L156 480 L101 489Z', '#384957');
    for (let i = 0; i < 7; i++)
      line(104 + i * 7.1, 478 - i * 0.9, 108 + i * 7.1, 477 - i * 0.9, '#a7b7ba', 1.8);
    fillPath('M97 492 L146 484 L152 488 L150 493 L98 502Z', '#85949a');
    fillPath('M114 315 Q118 304 139 306 L164 304 L185 305 L205 301 L234 303 L248 299 L255 305 L249 310 Q209 309 189 313 L152 312 L133 316Z', '#d0d8d2');
    // Signal beacon, wiper and the twin bars of the exterior mirror.
    fillPath('M155 303 L182 301 L181 305 L154 308Z', '#3e4a55');
    fillPath('M159 299 L159 288 Q164 280 175 285 L179 299Z', '#c8945f');
    fillPath('M163 287 Q169 284 173 287 L174 291 L162 292Z', '#eec89a');
    line(164, 295, 176, 294, '#926b59', 1.6);
    ink('M259 377 L271 365 L272 337 L286 334', '#263c4b', 2.7);
    ink('M267 370 L280 368 L283 350', '#435562', 2.4);
    fillPath('M277 330 Q278 327 285 328 L292 330 L292 355 Q288 359 279 355Z', '#324452');
    fillPath('M281 331 L288 332 L289 350 L282 352Z', '#77909d');
    for (const x of [10, 216]) {
      const y = 514;
      ellipse(x, y, 52, 64, '#273642');
      ellipse(x + 1, y + 1, 47, 59, '#344555');
      ellipse(x + 1, y, 35, 46, '#273b4b');
      for (let k = 0; k < 38; k++) {
        const a = k * 2 * Math.PI / 38, px = x + Math.cos(a) * 47.7, py = y + Math.sin(a) * 59.4;
        group('', () => {
          poly([[-4, -2], [-2, -4], [4, -3], [2, 2], [-4, 3]], k % 4 === 0 ? '#75848a' : '#53636d');
        }, 'translate(' + n(px) + ' ' + n(py) + ') rotate(' + n(a * 180 / Math.PI + 75) + ')');
      }
      ellipse(x, y, 28.5, 38, '#7a8990');
      ellipse(x - 1, y + 0.5, 24, 32, '#526575');
      ellipse(x + 0.8, y + 1, 17.8, 24, '#91a1a5');
      ellipse(x, y, 10.3, 15.3, '#4a606d');
      for (let k = 0; k < 8; k++) {
        const a = k * Math.PI / 4;
        ellipse(x + Math.cos(a) * 17, y + Math.sin(a) * 24, 2.1, 2.8, '#374c5a');
        line(x + Math.cos(a) * 17 - 1, y + Math.sin(a) * 24 - 1, x + Math.cos(a) * 17 + 1, y + Math.sin(a) * 24 - 1, '#c4cfcc', 1);
      }
      ink('M' + (x - 28) + ' ' + (y - 8) + ' q2 -25 19 -29', salt, 1.8);
    }
    fillPath('M157 491 Q166 455 193 444 Q221 433 244 444 Q271 453 286 482 L279 486 Q265 454 239 450 Q198 440 178 469 L169 492Z', '#7d878d');
    fillPath('M163 478 Q177 446 202 444 L219 440 L224 442 L238 441 L246 445 L259 449 L265 454 Q235 440 213 446 Q188 448 171 476Z', '#c8d2d1');
  });
  const arm = (a, b, w, c) => {
    let q = project(pt(...a)), r = project(pt(...b));
    line(...q, ...r, c, w);
  };
  arm([267, 478, 15], [325, 526, 32], 10, '#334451');
  arm([271, 482, 24], [324, 526, 43], 3, '#8b9b9d');
  arm([268, 509, 4], [310, 499, 47], 7, '#485d69');
  const shapeAt = (t, v) => {
    const bend = Math.sin(Math.PI * v);
    return pt(302 + 64 * t + 33 * v - 22 * bend, 483 - 13 * t + 72 * v - 17 * t * v, 44 - 178 * t + v * 2);
  };
  const bladeColors = ['#b0b9b8', '#a9917d', '#a78876', '#987d73', '#856f68', '#756972', '#6d6972', '#596372'];
  for (let j = 0; j < 8; j++) {
    const v = j / 8, vv = (j + 1) / 8;
    face([shapeAt(0, v), shapeAt(1, v), shapeAt(1, vv), shapeAt(0, vv)], bladeColors[j]);
  }
  for (let k = 0; k < 32; k++) {
    let t = between(0.04, 0.94), v = between(0.08, 0.91);
    edge(shapeAt(t, v), shapeAt(Math.min(1, t + between(0.03, 0.32)), v + between(-0.02, 0.02)), '#c3b6a3', between(0.65, 2.1));
  }
  for (const t of [0.02, 0.95]) {
    let pts = [];
    for (let j = 0; j <= 11; j++)
      pts.push(project(shapeAt(t, j / 11)));
    ink('M' + pts.map(q => q.map(n).join(' ')).join('L'), '#b2a495', t < 0.1 ? 3 : 1.8);
  }
  face([shapeAt(0, 0.88), shapeAt(1, 0.88), shapeAt(1, 1.02), shapeAt(0, 1.02)], '#485a68');
  for (let k = 0; k <= 6; k++) {
    let a = project(shapeAt(k / 6, 0.929));
    ellipse(a[0], a[1], 1.6, 1.35, '#b8c3c3');
  }
  edge(shapeAt(0, 0.99), shapeAt(1, 0.99), '#c0ccca', 2.5);
  const lip = [];
  for (let k = 0; k <= 24; k++)
    lip.push(project(shapeAt(k / 24, -between(0.018, 0.07))));
  for (let k = 24; k >= 0; k--)
    lip.push(project(shapeAt(k / 24, between(0.018, 0.05))));
  poly(lip, '#d2d8cd');
  edge(shapeAt(0.98, 0), pt(366, 422, -131), '#787d80', 2.1);
  edge(pt(366, 422, -131), pt(366, 412, -131), '#c09877', 2.1);
}

function station() {
  plane(-240, () => {
    fillPath('M794 107 L1090 78 L1090 99 L795 124Z', '#394a5b');
    fillPath('M795 107 L807 102 L828 103 L844 99 L856 101 L881 96 L894 99 L943 91 L962 91 L979 87 L1017 86 L1040 81 L1051 83 L1076 77 L1090 78 L1090 84 L796 112Z', '#b9c6c6');
    fillPath('M795 116 L1090 89 L1090 106 L811 130Z', '#637684');
    for (let i = 0; i < 10; i++) {
      let x = 820 + i * 29;
      line(x, 117 - i * 2.5, x + 6, 120 - i * 2.5, '#3d5166', 2);
    }
    fillPath('M806 120 L885 112 L884 119 L811 129Z', '#354b5b');
    fillPath('M809 121 L878 114 L877 118 L811 126Z', '#eed9ad');
    ink('M813 123 L874 116', '#fff0c5', 2.2);
    fillPath('M964 111 L972 110 L973 563 L964 564Z', '#405669');
    line(965, 114, 965, 561, '#80939d', 2.6);
  }, 'shelter-canopy', stationOffset);
  plane(-245, () => local(884 + stationOffset, 0, 1, 1, () => {
    fillPath('M-5 228 L5 229 L5 620 L-6 621Z', '#4e6476');
    line(-3, 234, -4, 619, '#a7b6b9', 2.3);
    fillPath('M-42 165 Q-42 161 -37 161 L35 161 Q40 161 40 167 L40 264 Q40 269 35 269 L-38 269 Q-42 269 -42 264Z', '#445c6a');
    markerPlane('M-39 165 L36 164 L36 264 L-39 265Z', '#b5c2bf', [-40, 164, 40, 268], -15, 6, '#879ca2', 0.18);
    rect(-34, 170, 65, 40, '#435f70');
    fillPath('M-17 182 Q-17 176 -10 175 L9 175 Q16 175 16 182 L16 199 L13 201 L13 205 L8 205 L8 201 L-9 201 L-9 205 L-14 205 L-14 200 L-17 199Z', '#d5dfd7');
    fillPath('M-12 181 Q-12 179 -10 179 L9 179 L12 181 L12 190 L-12 190Z', '#486777');
    line(-12, 196, -9, 196, '#506b78', 2.5);
    line(8, 196, 11, 196, '#506b78', 2.5);
    textAt('山口', -1, 234, 20, '#314d60', 600, 'middle');
    line(-31, 241, 29, 241, '#83979e', 1);
    textAt('夜班线', -4, 255, 10.5, '#435e6d', 400, 'middle');
    for (const x of [-36, 32])
      for (const y of [168, 261])
        ellipse(x, y, 1.2, 1.2, '#667d86');
    fillPath('M-42 163 L-38 159 L-25 160 L-18 157 L2 159 L13 157 L33 158 L40 160 L39 165 L-39 167Z', '#d1d8d1');
    // Small glazed night timetable, fastened to the same sign mast.
    fillPath('M-23 306 L19 305 L20 379 L-22 380Z', '#536b7c');
    rect(-19, 310, 35, 64, '#adb9b9');
    rect(-17, 313, 31, 9, '#667f8c');
    textAt('N07', -12, 320, 7, '#e1ddd0', 600);
    for (let i = 0; i < 4; i++) {
      const y = 329 + 10 * i;
      line(-16, y, 12, y, '#83979c', 0.7);
      textAt(['21:10', '22:20', '23:40', '00:30'][i], -12, y + 6, 5.4, '#4f6677');
    }
    // Snow on the bench turns from the back slats onto the seat; supports
    // are drawn underneath so the slats cross their uprights cleanly.
    fillPath('M39 434 L44 433 L46 537 L41 538Z M138 425 L143 425 L145 528 L140 529Z', '#687d88');
    fillPath('M32 475 L39 475 L38 555 L32 556Z M137 467 L143 466 L143 546 L137 547Z', '#4e6474');
    fillPath('M44 475 L50 474 L65 518 L60 518Z M130 468 L136 468 L151 511 L146 512Z', '#82939c');
    fillPath('M28 463 L138 454 L152 460 L37 472Z', '#b8c3c5');
    fillPath('M37 471 L152 460 L152 466 L37 478Z', '#617783');
    fillPath('M28 463 L37 471 L37 478 L28 469Z', '#7f949e');
    fillPath('M36 435 L151 426 L151 439 L36 450Z', '#788d97');
    line(38, 436, 149, 427, '#bac7c8', 2.9);
  }));
}

function air() {
  const tones = ['#d7dfdb', '#afc0c9', '#f2e9d2'];
  function lift(x0, y0, l, h, count, slope, col, opacity) {
    for (let i = 0; i < count * settings.snow; i++) {
      const t = random(), x = x0 + l * t, y = y0 + Math.sin(t * 4.9) * h + slope * l * t + between(-1, 1) * h * Math.sin(Math.PI * t) * 1.4;
      const len = between(1.2, 12) * (1.15 - 0.45 * Math.abs(0.5 - t));
      chiselStroke(x, y, x + len, y + len * slope, between(0.4, 1.4), col, opacity * between(0.2, 0.9));
    }
  }
  lift(280, 112, 182, 3.8, 78, -0.12, '#b2c4d1', 0.44);
  lift(866, 83, 184, 3, 56, -0.09, '#a9c0cf', 0.34);
  lift(-39, 274, 217, 6, 62, -0.12, '#c2d0ce', 0.45);
  lift(531, 324, 197, 5.5, 49, -0.12, '#d4ded6', 0.67);
  lift(733, 409, 168, 7, 46, -0.16, '#bdcbd0', 0.62);
  lift(-58, 646, 236, 4.7, 93, -0.105, '#cedbd8', 0.55);
  lift(209, 615, 282, 6, 157, -0.126, '#e3e2d8', 0.8);
  lift(578, 635, 232, 6.5, 106, -0.16, '#d9e2de', 0.7);
  lift(1027, 607, 264, 5.5, 108, -0.11, '#e9e7d2', 0.68);
  for (let i = 0; i < 152 * settings.snow; i++) {
    let x = between(-10, W), y = between(148, H), l = between(0.9, 7.6);
    chiselStroke(x, y, x + l, y - l * 0.23, between(0.5, 1.45), tones[i % 3], between(0.13, 0.59));
  }
}
// Native vector paper tooth and chipped chisel edges keep the editable file
// independent of raster texture assets.

function paper() {
  let grain = '';
  for (let i = 0; i < 1160; i++) {
    const x = n(random() * 93), y = n(random() * 97), dx = n(between(0.12, 1.5)), dy = n(between(-0.3, 0.43)), o = n(between(0.025, 0.15)), w = n(between(0.3, 0.8));
    grain += '<path d="M' + x + ' ' + y + 'l' + dx + ' ' + dy + '" stroke="' + (i % 3 ? '#f1e6cf' : '#18263d') + '" opacity="' + o + '" stroke-width="' + w + '"/>';
  }
  defs.push('<pattern id="paper-fibres" width="93" height="97" patternUnits="userSpaceOnUse">' + grain + '</pattern>');
  const maskId = 'quiet-skin';
  const cheek = (p, give) => {
    const origin = project([p.x, p.y, p.z]), basisX = project([p.x + p.s * p.mirror, p.y, p.z]), basisY = project([p.x, p.y + p.s, p.z]);
    const m = [basisX[0] - origin[0], basisX[1] - origin[1], basisY[0] - origin[0], basisY[1] - origin[1], ...origin];
    const headTransform = give ? 'rotate(4)' : 'translate(19 11) rotate(12)';
    return '<g transform="matrix(' + m.map(q => +q.toFixed(6)).join(' ') + ')"><g transform="' + headTransform + '"><path d="M-10 -15 Q3 -24 19 -19 L25 6 Q23 21 11 25 Q-9 23 -18 6Z" fill="#282828"/></g></g>';
  };
  defs.push(`<mask id="${maskId}" maskUnits="userSpaceOnUse" x="0" y="0" width="${W}" height="${H}"><rect width="${W}" height="${H}" fill="white"/>` + cheek(giver, true) + cheek(receiver, false) + '</mask>');
  data.push('<g mask="url(#' + maskId + ')">');
  rect(0, 0, W, H, 'url(#paper-fibres)');
  data.push('</g>');
}

setup();
group('mountain-pass', mountains);
group('road-in-snow', ground);
group('bus-stop', station);
group('vehicle', truck);
group('cast-shadows', () => {
  shadow(giver, true);
  shadow(receiver, false);
});
worker(giver, true);
worker(receiver, false);
coat();
worker(giver, true, 'hands');
worker(receiver, false, 'hands');
group('air', air);
group('paper', paper);
const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${settings.width}" height="${settings.width * H / W}" viewBox="0 0 ${W} ${H}">` + '<title>风从衣服里经过</title><desc>山口夜班公交站，风鼓起两个维修工人正在交接的防风外套。</desc><defs><style>@font-face{font-family:Pass Sans;src:url(data:font/ttf;base64,' + embeddedFont + ') format(&quot;truetype&quot;)}</style>' + defs.join('') + '</defs>' + data.join('\n') + '</svg>';
fs.mkdirSync(path.dirname(out), { recursive: true });
fs.writeFileSync(out + '.svg', svg);
const rendered = new Resvg(svg, {
  font: {
    fontFiles: [fontFile],
    loadSystemFonts: false,
    defaultFontFamily: 'Pass Sans'
  }
}).render();
fs.writeFileSync(out + '.png', rendered.asPng());
