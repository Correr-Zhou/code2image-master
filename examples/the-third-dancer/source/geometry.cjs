const add = (a, b) => a.map((v, i) => v + b[i]), sub = (a, b) => a.map((v, i) => v - b[i]),
      mul = (a, k) => a.map(v => v * k), dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0),
      mag = a => Math.sqrt(dot(a, a)), unit = a => mul(a, 1 / (mag(a) || 1)),
      lerp = (a, b, t) => add(a, mul(sub(b, a), t));
const fmt = n => (+n.toFixed(3)).toString(), pt = a => a.map(fmt).join(' '),
      D = (d, fill, extra = '') => `<path d="${d}" fill="${fill}" ${extra}/>`;
const poly = (ps, c, attr = '') => D('M' + ps.map(pt).join(' L') + 'Z', c, attr);
function spline(ps, c, close = true, k = .85, attr = '') {
  let d = 'M' + pt(ps[0]), n = ps.length;
  const at = i => ps[close ? (i + n) % n : Math.max(0, Math.min(n - 1, i))];
  for (let i = 0; i < (close ? n : n - 1); i++) {
    const a = at(i), b = at(i + 1);
    d += ' C' + pt(add(a, mul(sub(b, at(i - 1)), k / 6))) + ' ' +
        pt(sub(b, mul(sub(at(i + 2), a), k / 6))) + ' ' + pt(b);
  }
  return D(d + (close ? 'Z' : ''), c, attr);
}
const group = (id, html, attr = '') => `<g id="${id}" ${attr}>${html}</g>`;
const line = (a, b, color, width) =>
    D('M' + pt(a) + 'L' + pt(b), 'none',
      `stroke="${color}" stroke-width="${fmt(width)}" stroke-linecap="round"`);
// Two-link IK in metres. The pole sets the direction of the knee or elbow.
function ik(a, b, hint, lengths) {
  const v = sub(b, a), dir = unit(v), d = Math.min(mag(v), lengths[0] + lengths[1] - .00001);
  const pole = sub(hint, a), n = unit(sub(pole, mul(dir, dot(pole, dir))));
  const along = (d * d + lengths[0] ** 2 - lengths[1] ** 2) / (2 * d);
  return [
    a, add(add(a, mul(dir, along)), mul(n, Math.sqrt(Math.max(0, lengths[0] ** 2 - along ** 2)))), b
  ];
}
const parameters = require('./parameters.json');
const room = {
  lamp: parameters.light
};
// Orthographic view onto the rehearsal wall. Z is up, Y runs toward the light.
function makeCam(
    {yaw = 10, tilt = 11, scale = 170, focus = [.8, 1.18, 1.12], cx = 600, cy = 361} = {}) {
  const ang = yaw * Math.PI / 180, el = tilt * Math.PI / 180,
        r = [Math.cos(ang), -Math.sin(ang), 0],
        u = [-Math.sin(ang) * Math.sin(el), -Math.cos(ang) * Math.sin(el), Math.cos(el)],
        front = [Math.sin(ang) * Math.cos(el), Math.cos(ang) * Math.cos(el), Math.sin(el)];
  return {
    project(p) {
      let v = sub(p, focus);
      return [cx + scale * dot(v, r), cy - scale * dot(v, u)];
    },
    depth: p => dot(p, front),
    scale,
    focus
  };
}
function scene() {
  const grip = parameters.crossedHands;
  function body(name, sh, hip, head, arms, legs) {
    const solve = (cfg, lens) => cfg.map(([a, b, p]) => ik(a, b, p, lens));
    return {
      name,
      c: parameters.palette[name],
      sh,
      hip,
      head,
      arms: solve(arms, [.308, .287]),
      legs: solve(legs, [.475, .458])
    };
  }
  let A = body(
      'turning', [-.63, 2.02, 1.40], [-.57, 2.04, .94], [-.64, 2.03, 1.61],
      [
        [[-.74, 2.02, 1.41], [-.92, 2.04, 1.87], [-1.25, 2.12, 1.70]],
        [[-.52, 1.99, 1.44], add(grip, [-.032, .015, -.055]), [-.51, 2.40, 1.83]]
      ],
      [
        [[-.63, 2.04, .94], [-.93, 2.27, .34], [-1.48, 2.04, .65]],
        [[-.53, 2.00, .94], [-.68, 1.97, .088], [-.84, 1.85, .43]]
      ]);
  let B = body(
      'leading', [.34, 1.39, 1.44], [.28, 1.38, .94], [.33, 1.40, 1.66],
      [
        [[.45, 1.37, 1.47], [.96, 1.35, 1.67], [.66, 1.40, 1.82]],
        [[.21, 1.42, 1.46], add(grip, [.045, -.018, -.038]), [.18, 1.70, 1.82]]
      ],
      [
        [[.35, 1.38, .94], [1.165, 1.37, .905], [.89, 1.18, 1.00]],
        [[.21, 1.30, .91], [.075, .99, .082], [-.02, 1.38, .44]]
      ]);
  return [A, B];
}
function posed(b, proj, s) {
  return {
    ...b,
    sh: proj(b.sh),
    hip: proj(b.hip),
    head: proj(b.head),
    arms: b.arms.map(c => c.map(proj)),
    legs: b.legs.map(c => c.map(proj)),
    s
  };
}
// Intersection between a light-to-body ray and the wall at Y = 0.
function castWorld(p) {
  const L = room.lamp, t = (0 - L[1]) / (p[1] - L[1]);
  return add(L, mul(sub(p, L), t));
}
function svg(contents) {
  const {width, height, title} = parameters;
  const metadata = title.replaceAll('&', '&amp;').replaceAll('<', '&lt;');
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${
      height}" viewBox="0 0 1200 675"><title>${metadata}</title>${contents}</svg>`;
}
module.exports = {
  scene,
  makeCam,
  posed,
  castWorld,
  svg,
  add,
  sub,
  mul,
  lerp,
  fmt,
  pt,
  D,
  poly,
  line,
  spline,
  group
};
