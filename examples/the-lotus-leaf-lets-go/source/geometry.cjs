/* Shared spatial construction. World axes are right, away across the pond, and up.
   Working picture coordinates are 1000 × 562.5. */
const params = require('./parameters.json');
const {sin, cos, PI, sqrt, hypot} = Math, rad = x => x * PI / 180;
const mix = (a, b, t) => a + (b - a) * t, V = (a, b, t) => a.map((x, i) => mix(x, b[i], t)),
      add = (a, b) => a.map((x, i) => x + b[i]), mul = (a, t) => a.map(x => x * t),
      sub = (a, b) => a.map((x, i) => x - b[i]), dot = (a, b) => a.reduce((s, x, i) => s + x * b[i], 0),
      unit = a => mul(a, 1 / hypot(...a)),
      cross =
          (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const fmt = v => Number(v.toFixed(3)), xy = p => p.slice(0, 2).map(fmt).join(' '),
      seq = (n, fn) => Array.from({length: n}, (_, i) => fn(i)),
      sampled = (n, fn) => seq(n + 1, i => fn(i / n)),
      clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const color = (c, d, t) => '#' +
    [1, 3, 5]
        .map(
            i => Math.round(mix(parseInt(c.slice(i, i + 2), 16), parseInt(d.slice(i, i + 2), 16),
                                clamp(t)))
                     .toString(16)
                     .padStart(2, '0'))
        .join('');
const rng = seed => () => {
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
  return seed / 4294967296
};
function cat(a, b, c, d, t) {
  return b.map(
      (v, i) => .5 *
          ((2 * v) + (-a[i] + c[i]) * t + (2 * a[i] - 5 * v + 4 * c[i] - d[i]) * t * t +
           (-a[i] + 3 * v - 3 * c[i] + d[i]) * t * t * t))
}
const line = (pts, closed = false) => 'M' + pts.map(xy).join(' L') + (closed ? ' Z' : '');
function curve(p, close = false) {
  if (p.length < 3) return line(p, close);
  const at = i => close ? p[(i + p.length) % p.length] : p[clamp(i, 0, p.length - 1)];
  let s = 'M' + xy(p[0]);
  for (let i = 0; i < (close ? p.length : p.length - 1); i++)
    s += ' C' + xy(add(at(i), mul(sub(at(i + 1), at(i - 1)), 1 / 6))) + ' ' +
        xy(sub(at(i + 1), mul(sub(at(i + 2), at(i)), 1 / 6))) + ' ' + xy(at(i + 1));
  return s + (close ? ' Z' : '')
}
const path = (d, fill = 'none', stroke = 'none', w = 1, more = '') => '<path d="' + d + '" fill="' +
    fill + '" stroke="' + stroke + '" stroke-width="' + fmt(w) + '" ' + more + '/>';
const ell = (x, y, rx, ry, c, more = '') => '<ellipse cx="' + fmt(x) + '" cy="' + fmt(y) + '" rx="' +
    fmt(rx) + '" ry="' + fmt(ry) + '" fill="' + c + '" ' + more + '/>';
const g = (id, body, more = '') => '<g id="' + id + '" ' + more + '>' + body + '</g>';
const stops = a =>
    a.map(([t, c,
            o = 1]) => '<stop offset="' + t + '" stop-color="' + c + '" stop-opacity="' + o + '"/>')
        .join('');
const gradient = (id, a, b, s) => '<linearGradient id="' + id +
    '" gradientUnits="userSpaceOnUse" x1="' + fmt(a[0]) + '" y1="' + fmt(a[1]) + '" x2="' + fmt(b[0]) +
    '" y2="' + fmt(b[1]) + '">' + stops(s) + '</linearGradient>';
const doc = (defs, art, w = 2560) => '<svg xmlns="http://www.w3.org/2000/svg" width="' + w +
    '" height="' + w * 9 / 16 +
    '" viewBox="0 0 1000 562.5" stroke-linejoin="round" stroke-linecap="round"><defs>' + defs +
    '</defs>' + art + '</svg>';
function camera({az = 0, el = 44, zoom = 1, dx = 0, dy = 0} = {}) {
  const a = rad(az), e = rad(el), right = [cos(a), sin(a), 0],
        up = [-sin(a) * sin(e), cos(a) * sin(e), cos(e)], toward = cross(right, up);
  const project =
      p => [500 + dx + zoom * dot(p, right), 281.25 + dy - zoom * dot(p, up), dot(p, toward)];
  return {
    project, right, up, toward, zoom
  }
}
// Ordered edge landmarks. Most of the near half turns underneath the surface.
const revisionCamera = {
  az: -23,
  el: 62,
  zoom: 1.04,
  dx: 2,
  dy: -17
};
function onView(x, y, z) {
  const c = camera(revisionCamera), r = (x - 502) / 1.04, b = (281.25 - 17 - y) / 1.04;
  const yground = (b - z * c.up[2]) / Math.sin(rad(62)), a = rad(-23);
  return [r * cos(a) - yground * sin(a), r * sin(a) + yground * cos(a), z]
}
const rimControls = [
  [645, 291, 64], [616, 322, 52], [575, 352, 59], [557, 397, 77],  [543, 426, 54],  [492, 444, 32],
  [456, 477, 39], [438, 510, 48], [400, 535, 30], [358, 574, 45],  [290, 620, 39],  [210, 639, 40],
  [136, 656, 58], [35, 658, 74],  [-41, 620, 52], [-113, 510, 39], [-139, 402, 66], [-125, 300, 82],
  [-85, 237, 63], [-28, 224, 88], [40, 212, 65],  [98, 191, 79],   [148, 202, 55],  [195, 229, 33],
  [249, 240, 41], [283, 252, 42], [331, 249, 65], [370, 266, 52],  [418, 286, 38],  [466, 297, 42],
  [508, 294, 62], [541, 283, 73], [564, 269, 91], [595, 282, 76],  [618, 287, 67]
].map(q => onView(...q));
const N = rimControls.length, wrap = (x, n) => ((x % n) + n) % n;
function smoothRim(t) {
  let i = Math.floor(t), f = t - i;
  return cat(...[-1, 0, 1, 2].map(j => rimControls[wrap(i + j, N)]), f)
}
const hub = onView(137, 437, 8);
// Minute scallops and occasional weather bites describe the dry rim. Keep the bead shelf intact.
const bites = [
  [2.26, 3, .09], [5.27, 2, .12], [20.28, 3.6, .09], [21.83, 2, .1], [23.32, 4.2, .08],
  [25.19, 2.4, .16], [26.9, 6.5, .10], [27.09, 3.4, .08], [29.18, 2.3, .13], [31.3, 2, .10]
];
function rim(t) {
  t = wrap(t, N);
  const q = smoothRim(t), n = unit(sub(q, hub));
  let d = 1.63 * sin(4.65 * t + .4) + .85 * cos(9.6 * t) + .38 * sin(20.2 * t - .6);
  for (const [b, h, w] of bites) d -= h * Math.max(0, 1 - Math.abs(t - b) / w);
  d *= Math.min(1, Math.min(t, N - t) * 1.5);
  return add(q, mul(n, d))
}
function leaf(t, r) {
  const a = t * 2 * PI / N, twist = .52 * sin(PI * r) * sin(a * 1.6 + .8), b = rim(t + twist);
  let q = V(hub, b, r);
  q[2] += (-15 + 7 * sin(a * 4 + .9)) * sin(r * PI) + 4 * sin(12 * a + .3) * sin(PI * r) * r;
  return q
}
function roll(t) {
  const top = rim(t), norm = unit(sub(rim(t + .01), rim(t - .01)).slice(0, 2));
  let h = 2 + 16 * Math.pow(Math.max(0, sin(PI * (t + .1) / 12.5)), .72) * (t < 12.5 ? 1 : 0) +
      8 * Math.max(0, cos((t - 29) * .7)) * (t > 23 ? 1 : 0);
  return add(top, [norm[1] * h * .55, -norm[0] * h * .55, -h]);
}
const sun = unit([-.48, .63, 1.0]);
const pose = {
  anchor: onView(751, 209, 121),
  u: unit(sub(onView(752, 208.38, 121.19), onView(751, 209, 121))),
  v: unit([-.095, .995, 0]),
  scale: 1.0,
  farLift: .23,
  nearLift: .14
};
function mapFly(p, u, v, z = 0) {
  return add(p.anchor, mul(add(add(mul(p.u, u), mul(p.v, v)), [0, 0, z]), p.scale))
}
function matrix(cam, p, u, v, w = 0, liftPer = 0) {
  let o = cam.project(mapFly(p, u, v, w)), a = sub(cam.project(mapFly(p, u + 1, v, w)), o),
      b = sub(cam.project(mapFly(p, u, v + 1, w + liftPer)), o);
  return 'matrix(' + [a[0], a[1], b[0], b[1], o[0], o[1]].map(fmt).join(' ') + ')'
}
const beadSupport = () => leaf(34.58, .994), beadRadius = params.beadRadius, contactAngle = rad(128);
function beadFrame(cam, foot = beadSupport(), radius = beadRadius) {
  // Sessile cap at a hydrophobic rim. Body center is one cap depth above the pinned contact.
  const n = unit(cross(sub(leaf(.01, .985), leaf(-.01, .985)), sub(leaf(0, 1), leaf(0, .98))));
  if (n[2] < 0) n.forEach((v, i) => n[i] = -v);
  // Gravity makes the cap almost upright; the base follows the local slope.
  const axis = unit(V([0, 0, 1], n, .3)), centre = add(foot, mul(axis, -radius * cos(contactAngle))),
        cp = cam.project(centre), fp = cam.project(foot), r = radius * cam.zoom;
  return {
    axis, centre, cp, fp, r, foot
  }
}
function folded(t, s) {
  const f = clamp((t + 2.55) / 8.3), amp = Math.pow(Math.max(0, sin(PI * f)), .69);
  const q = leaf(t, 1 - s * .095 * amp);
  q[2] += amp * (7.5 * s + 4.2 * sin(s * PI));
  return q
}

module.exports = {
  rad,
  mix,
  V,
  add,
  mul,
  sub,
  dot,
  unit,
  cross,
  fmt,
  xy,
  seq,
  sampled,
  clamp,
  color,
  rng,
  cat,
  line,
  curve,
  path,
  ell,
  g,
  stops,
  gradient,
  doc,
  camera,
  rimControls,
  N,
  wrap,
  rim,
  hub,
  leaf,
  roll,
  sun,
  pose,
  mapFly,
  matrix,
  beadSupport,
  beadRadius,
  contactAngle,
  beadFrame,
  folded,
  onView,
  bites
};
