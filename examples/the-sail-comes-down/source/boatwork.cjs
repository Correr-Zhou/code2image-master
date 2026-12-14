const {ink, paper, add, sub, mul, norm, unit, mix, sample, coords, clamp} = require('./native.cjs');
const {boat, boomAt, cloth, mastFoot, mastTop} = require('./geometry.cjs');
const {arc, chainGrain, clip} = require('./surfaces.cjs');
const {windPressure} = require('./parameters.json');
const pi = Math.PI, sin = Math.sin;
function rig(d, p, r) {
  const a = p(mastFoot), b = p(mastTop);
  chainGrain(d, a, b, 23, 4, paper, r);
  const sh = cloth(.28, 0, windPressure), q = p(sh);
  const top = p(mastTop);
  d.ellipse(add(top, [0, 2.4]), 4.3, 4.6);
  const block = p(add(sh, [0, 0, .058]));
  d.ellipse(block, 4.7, 8.7);
  d.ellipse(add(block, [0, -1]), 1.9, 3.1, paper);
  d.stroke([add(block, [-4, 4]), add(q, [-5, 6]), add(q, [5, 4]), add(block, [4, 2])], 1.6);
  // Lashings travel over the head of the sail and round the tapered lug yard.
  for (let u of [.02, .145, .27, .39, .52, .64, .75, .85, .975]) {
    const pt = p(cloth(u, 0, windPressure));
    d.path('M' + coords(add(pt, [-4, -3])) + 'q-3 -4 -5 0l3 11q1.7 2 3 -1Z', ink);
    d.stroke([add(pt, [-6, -2]), add(pt, [-4, 5])], .85, paper);
  }
  const low = p(boomAt(-1.92)), end = p(boomAt(2.74)), axis = unit(sub(end, low)), n = norm(axis);
  d.cut(
      [
        add(low, mul(n, -2.5)), add(mix(low, end, .29), mul(n, -1.1)),
        add(mix(low, end, .63), mul(n, -2.2)), add(end, mul(n, -1.4))
      ],
      1.6, paper);
  for (let k of [.14, .15, .16, .17, .89, .90, .91, .92]) {
    const a = mix(low, end, k);
    d.stroke([add(a, [-3, 3.6]), add(a, [0, -3.4])], 1.75, paper);
  }
}
function deck(d, p, r) {
  // Occasional thwart and ribs run down to the near gunwale, their ends hidden by the hull.
  for (let t of [.17, .25, .37, .59, .67, .81]) {
    let x = boat(t, 0)[0], y = boat(t, 1)[1], z = boat(t, 1)[2];
    const ps = sample(22, v => p([x, .95 * y - 1.84 * y * v, z - .025 - .095 * Math.sin(pi * v)]));
    d.cut(ps, 2.65, ink, .4);
  }
  const pts = sample(85, t => p(add(boat(t, 1), [0, 0, -.043])));
  d.cut(pts, 3.1);
  // Short weathered mast partner and pin-rack rooted in the boat, with the fall laid in a coil.
  const a = p([-1.22, .1, .77]);
  d.poly([add(a, [-16, 0]), add(a, [-9, -6]), add(a, [13, -7]), add(a, [15, 0]), add(a, [-10, 6])]);
  for (let j = 0; j < 4; j++) {
    let c = add(a, [23 + j * 1.8, 0 - j * 1.6]), rx = 15 + j * 1.8, ry = 4 + j * .65;
    d.stroke(
        sample(
            45,
            t =>
                [c[0] + rx * Math.cos(2 * pi * t),
                 c[1] + ry * Math.sin(2 * pi * t) + .8 * sin(2 * pi * t * 2 + j)]),
        1.9);
  }
}
function hull(d, side, r) {
  // Light breaks along individual strakes, intermittently on the tarred lower hull.
  for (let [v, start, end, w] of [
           [.132, .012, .62, 3.3], [.164, .06, .89, 1.5], [.36, .017, .57, 2.2], [.371, .66, .989, 1.2],
           [.473, .27, .84, 2.1], [.615, .02, .56, 2.7], [.746, .28, .97, 1.4], [.895, .04, .48, 2.45],
           [.95, .33, .983, 4.25]]) {
    d.cut(sample(103, t => {
            let u = start + (end - start) * t;
            const q = side(u, v + .008 * sin(6 * u + v));
            return add(q, [0, .31 * sin(u * 285 + v * 20)]);
          }), w, paper, .55);
  }
  for (let j = 0; j < 110; j++) {
    let u = r() * .96, v = .07 + r() * .85;
    if (u > .26 && u < .70 && v > .51 && r() > .27) continue;
    let l = .006 + r() ** 2 * .124;
    d.cut(
        sample(
            20,
            t => side(
                Math.min(.999, u + l * t),
                v + .004 * sin(t * 7 + j) + (.015 + .01 * sin(j)) * sin(t * pi))),
        .52 + r() ** 1.4 * 1.98, paper);
  }
  // Weatherboard ends splay around the stem and stern.
  for (let end of [0, 1]) {
    for (let k = 0; k < 27; k++) {
      let u = end ? (.992 - r() * .078) : (.008 + r() * .068);
      let v0 = r() * .54, len = .16 + r() * .51;
      let ps = sample(
          25,
          t => side(
              clamp(u + (end ? -1 : 1) * .033 * t + .0019 * sin(t * 5), .002, .998),
              clamp(v0 + len * t, 0, .97)));
      d.cut(ps, .8 + r() * 2.0, paper);
    }
  }
  for (let k = 0; k < 19; k++) {
    let u = .057 + .049 * k;
    for (let v of [.182, .58])
      if (r() > .20) {
        let q = side(u, v);
        d.poly([add(q, [-1.8, .3]), add(q, [0, -1]), add(q, [2, .1]), add(q, [.7, 1.3])], paper);
      }
  }
}
function net(d, side, r) {
  // A wet net is flaked over the gunwale. Floats are tied to its headrope; mesh opens under the weight.
  const a = side(.533, 0), b = side(.704, 0);
  function uv(u, v) {
    let q = mix(a, b, u);
    return [
      q[0] + (5 + 4 * sin(3 * pi * u)) * v,
      q[1] - 6.5 + 1.5 * sin(u * 15) + v * (11 + 32 * Math.max(0, sin(pi * u)) ** .75 + 6 * sin(3 * pi * u))
    ];
  }
  const hem = sample(60, t => uv(t, 1)), head = sample(45, t => uv(t, 0)),
        border = head.concat([...hem].reverse());
  d.poly(border, ink);
  clip(d, 'net-boundary', border);
  for (let i = -13; i < 32; i++) {
    for (let direction of [-1, 1]) {
      let pts = sample(18, t => uv(i / 18 + direction * t * .24, t));
      if (pts.every(v => v.every(Number.isFinite))) d.cut(pts, 1.1, paper, .22);
    }
  }
  d.end();
  d.stroke(hem, 1.35, paper);
  d.stroke(head, 3.1, paper);
  d.stroke(head, 1.6);
  for (let i = 0; i < 7; i++) {
    let u = .05 + i * .146 + (i % 2 ? .021 : -.003), q = uv(u, 0), s = .65 + r() * .38;
    d.put('<g transform="translate(' + coords(q) + ') rotate(' + (-13 + r() * 23) + ') scale(' + s + ')">');
    d.path('M-7 1Q-8 -6 -5 -8Q-1 -11 5 -8Q8 -6 7 1L5 5Q0 8 -5 5Z');
    d.path('M-4 -6Q0 -9 4 -6L4 -4Q0 -7 -4 -4Z M-4 1L5 0L4 2L-3 3Z', paper);
    d.end();
  }
}
function wharf(d, p, r) {
  const dx = -2.95, y = -.66, h = .89, front = -3.1;
  // Longitudinal splits and chisel facets in individual boards, in the plane of the top.
  for (let i = 0; i < 14; i++) {
    let x = dx - i * .38;
    for (let k = 0; k < 16; k++) {
      let u = r(), v = r() * .80, l = .065 + .72 * r() ** 1.3;
      const pts = sample(26, t => p([
                               x - .38 * (.024 + .95 * u + .018 * sin(8 * t + i) + .024 * sin(4 * t + k)),
                               y + (front - y) * Math.min(.995, v + t * l), h + .01
                             ]));
      d.cut(pts, .65 + r() ** 1.6 * 2.0, ink, .69);
    }
    for (let b of [.09, .90]) {
      let q = p([x - .305, y + (front - y) * b, h + .019]);
      d.ellipse(q, 1.5, 1.03);
      d.cut([add(q, [-2, -.9]), add(q, [1, -1.5]), add(q, [4, 0])], .8);
    }
  }
  // End grain and splits curl around a few nails in the fascia.
  for (let i = 0; i < 95; i++) {
    let v = r(), u = r(), x = dx - .05 - r() * 3.5;
    let ps;
    if (i < 50) {
      let y0 = y + (front - y) * u;
      ps = sample(18, t => p([
                        dx + .015, y0 + (front - y) * (1 - u) * (.18 + .65 * v) * t,
                        h - .044 - .225 * v + .008 * sin(t * 5 + i)
                      ]));
    } else
      ps = sample(20, t => p([x - .58 * t, front - .007, h - .055 - .2 * v + .014 * sin(6 * t + i)]));
    d.cut(ps, .65 + r() * 1.6, paper);
  }
  for (let x = dx - .15; x > -7.8; x -= 1.11) {
    let c = p([x + .08, front, h - .15]);
    d.ellipse(c, 2.7, 2.8, paper);
    d.ellipse(add(c, [.6, .1]), 1.65, 1.75, ink);
    for (let i = 0; i < 11; i++) {
      let xx = x + .013 + r() * .14, z0 = -.40 + r() * .70, z1 = Math.min(.55, z0 + .09 + r() * .82);
      d.cut(
          sample(24, t => p([xx + .006 * sin(7 * t + i), front - .012, z0 + (z1 - z0) * t])),
          .65 + r() * 1.5, paper);
    }
  }
}
function mooring(d, p, r) {
  const cleat = boat(.074, -1);
  cleat[2] += .035;
  const post = [-3.68, -2.17, 1.25], q = p(post), bt = p([post[0], post[1], .89]);
  // A square, checked timber bollard, with sawn top and double wrap.
  d.poly([
    add(q, [-8, -2]), add(q, [2, -4.7]), add(q, [11, -2]), add(bt, [10, 2]), add(bt, [-2, 6]),
    add(bt, [-8, 3])
  ]);
  d.poly([add(q, [-7, -2]), add(q, [2, -4]), add(q, [10, -2]), add(q, [1, .8])], paper);
  d.cut([add(q, [2, 0]), add(mix(q, bt, .6), [2, 0]), add(bt, [1, 4])], 1.5, paper);
  const ct = p(cleat);
  d.path('M' + coords(add(ct, [-14, -2])) + 'l9 0 0 -3 4 -1 3 3 10 -1 1 3 -9 2 -1 4 -7 0 -2 -4 -8 -1Z');
  const start = [post[0], post[1], 1.12];
  const line = sample(58, t => {
    let q = mix(start, cleat, t);
    q[2] -= .055 * 4 * t * (1 - t);
    return p(q);
  });
  d.stroke(line, 7.5, paper);
  d.stroke(line, 4.8);
  for (let i = 1; i < 58; i += 2) {
    let q = line[i];
    d.stroke([add(q, [-.8, 1.4]), add(q, [.9, -1.5])], .73, paper);
  }
  for (let k = 0; k < 2; k++) {
    let y = p(start)[1] + k * 3.8;
    d.stroke([[q[0] - 8, y - 1], [q[0] + 1, y + 1], [q[0] + 9, y - 2]], 3.1, paper);
    d.stroke([[q[0] - 8, y - 1], [q[0] + 1, y + 1], [q[0] + 9, y - 2]], 1.25);
  }
  // Rope fender squeezed between the gunwale and the end of the wharf.
  const f = p([-2.92, -.62, .61]);
  d.put('<g transform="translate(' + coords(f) + ') rotate(-10)">');
  d.path(
      'M-4 -17Q1 -22 6 -16Q11 -10 10 6Q8 23 2 25Q-5 24 -8 15Q-11 -2 -8 -12Z', ink,
      'stroke="' + paper + '" stroke-width="1.6"');
  for (let k = 0; k < 8; k++) {
    let y = -13 + k * 4.2;
    d.path('M-7 ' + y + 'l7 4 8 -4 -1 2 -7 5 -7 -4Z', paper);
  }
  d.path('M-3 -16Q-4 -23 1 -25Q5 -25 4 -18', 'none', 'stroke="' + ink + '" stroke-width="3.0"');
  d.end();
}
module.exports = {
  rig,
  deck,
  hull,
  net,
  wharf,
  mooring
};
