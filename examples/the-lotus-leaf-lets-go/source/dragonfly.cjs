const S = require('./geometry.cjs'), p = require('./parameters.json');
const {stroke} = require('./brush.cjs'), {cam} = require('./painting.cjs');
const {PI, sin, cos, pow, abs, exp} = Math, {
  mix,
  clamp,
  V,
  sub,
  add,
  mul,
  unit,
  fmt,
  color,
  seq,
  sampled,
  line,
  curve,
  path,
  ell,
  g,
  gradient,
  stops
} = S;
const U = (u, v, z = 0) => cam.project(S.mapFly(S.pose, u, v, z));
const ink = '#4d4934', vermilion = p.pigments.cinnabar;
function envelope(s, h) {
  // The hindwing has its widest anal field proximally. The forewing is narrower toward the root.
  const nodes = h ?
      [
        [0, 2.5], [.045, 9.4], [.12, 17.2], [.23, 26.6], [.33, 29], [.49, 25.4], [.66, 21.3],
        [.83, 16.3], [.93, 11.4], [.979, 6.5], [1, .48]
      ] :
      [
        [0, 2], [.045, 5.8], [.12, 9.2], [.23, 13.9], [.36, 17.2], [.52, 17.9], [.71, 16.3],
        [.85, 13.9], [.94, 10.2], [.98, 5.8], [1, .44]
      ];
  let i = 1;
  while (nodes[i][0] < s && i < nodes.length - 1) i++;
  let [x0, y0] = nodes[i - 1], [x1, y1] = nodes[i], t = clamp((s - x0) / (x1 - x0));
  const m0 = i > 1 ? (y1 - nodes[i - 2][1]) / (x1 - nodes[i - 2][0]) : (y1 - y0) / (x1 - x0);
  const m1 =
      i + 1 < nodes.length ? (nodes[i + 1][1] - y0) / (nodes[i + 1][0] - x0) : (y1 - y0) / (x1 - x0);
  return (2 * t * t * t - 3 * t * t + 1) * y0 + (t * t * t - 2 * t * t + t) * (x1 - x0) * m0 +
      (-2 * t * t * t + 3 * t * t) * y1 + (t * t * t - t * t) * (x1 - x0) * m1
}
function wing(h, side) {
  const far = side > 0, tag = (far ? 'far-' : 'near-') + (h ? 'hindwing' : 'forewing');
  const len = (h ? 112 : 125) * (far ? 1 : .98),
        lift = (far ? S.pose.farLift : S.pose.nearLift) + (h ? -.027 : .021);
  const rand = S.rng(p.seed + (far ? 37 : 136) + (h ? 70 : 2)), sweep = h ? -47 : (far ? 20 : 24);
  const loc = (s, f) => {
    const w = envelope(s, h), l = (h ? -5.8 : 2.2) + sweep * s + (h ? 4.3 : 9) * sin(PI * s) + .34 * w;
    return [l - w * f, side * (2.9 + len * s + .23 * sin(PI * 2 * s) * f)];
  };
  const sample = (f, n = 68) => sampled(n, s => loc(s, typeof f === 'function' ? f(s) : f));
  const out = curve([...sample(0), ...sample(1).reverse()], true);
  const pressure = far ? .80 : 1;
  let defs = gradient(tag + '-wash', loc(.02, .8), loc(.91, .18), [
    [0, '#bc8c4a', .83], [.15, '#dec996', .76], [.29, '#e6ddba', .53], [.51, '#ecead2', .33],
    [.77, '#c6d8ca', .45], [1, '#efe7c8', .62]
  ]);
  defs += gradient(
      tag + '-root', loc(0, .55), loc(h ? .34 : .2, .5),
      [[0, '#a16a35', .87], [.55, '#d7ad66', .49], [1, '#ddbd78', 0]]);
  let fill = path(
      out, 'url(#' + tag + '-wash)', ink, .69,
      'fill-opacity="' + fmt(1 - p.wingTransparency * .55) + '"');
  const basal = [
    ...sampled(18, s => loc((h ? .36 : .22) * s, 0)),
    ...sampled(18, s => loc((h ? .36 : .22) * (1 - s), 1))
  ];
  fill += path(curve(basal, true), 'url(#' + tag + '-root)');
  let cells = '', ribs = '', border = '';
  // Each rail springs from a parent at a node. The small oblique transverse veins
  // close irregular cells against these longitudinal veins and the trailing margin.
  const costa = s => 0, sc = s => .12 + .03 * sin(s * PI), radial = s => .28 + .033 * sin(PI * s * 1.4);
  const media = s => .515 - .048 * sin(s * PI * 1.5), cubital = s => .74 + .046 * sin(PI * s * .97);
  const branch = (from, to, at, width) => s => mix(from(s), to, clamp((s - at) / width) ** .82);
  const rails = [
    {b: 0, f: costa}, {b: 0, f: sc}, {b: 0, f: radial}, {b: .467, f: branch(radial, .401, .467, .22)},
    {b: 0, f: media}, {b: .192, f: branch(media, .653, .192, .21)}, {b: 0, f: cubital},
    {b: h ? .174 : .35, f: branch(cubital, .896, h ? .174 : .35, .19)}, {b: 0, f: s => 1}
  ];
  for (let i = 1; i < rails.length - 1; i++) {
    const rail = rails[i], pts = sampled(49, k => {
                             let s = mix(rail.b, .995, k);
                             return loc(s, rail.f(s))
                           });
    ribs += stroke(
        pts, t => (i === 1 || i === 2 ? .66 : .44) * (.97 - .54 * t) * pressure,
        i < 3 ? '#66543d' : '#7f7358', .96);
  }
  // Across the basal triangle, cross-veins go to the first *active* neighbor;
  // distal forks emerge directly from that neighbor's longitudinal vein.
  for (let row = 0; row < rails.length - 1; row++) {
    let rail = rails[row], s = rail.b + .021 + rand() * .018;
    while (s < .989) {
      let j = row + 1;
      while (j < rails.length - 1 && s < rails[j].b) j++;
      const other = rails[j], ds = (.031 + .021 * rand()) * (row === 0 ? .95 : 1) * (h ? .97 : 1),
            s2 = clamp(
                s + (row % 2 ? .012 : -.009) + .012 * (rand() - .5), Math.max(other.b, .002), .996);
      const a = loc(s, rail.f(s)), b = loc(s2, other.f(s2)), delta = sub(b, a);
      if (rand() < .14) {
        const n = Math.min(s + ds, .997), m = Math.min(s2 + ds, .996);
        cells += path(
            line([a, loc(n, rail.f(n)), loc(m, other.f(m)), b], true),
            rand() > .52 ? '#f7efd6' : '#b59e72', 'none', 1, 'opacity="' + fmt(.07 + .1 * rand()) + '"')
      }
      const wide = abs(delta[0]) > 4.6 && row > 2;
      const middle =
          add(V(a, b, .51), [(rand() - .5) * .52, side * (wide ? 1.00 : .26) * (rand() > .5 ? 1 : -1)]);
      cells += path(
          line([a, middle, b]), 'none', row === 0 ? '#7a694b' : '#81785b',
          (.22 + .10 * rand()) * pressure);
      s += ds
    }
  }
  for (const [a, b, f0, f1] of [
           [.01, .121, .17, .50], [.055, .17, .52, .754], [.131, .192, .75, .51]]) {
    ribs += path(
        curve(sampled(7, t => loc(mix(a, b, t), mix(f0, f1, t)))), 'none', '#736348', .54 * pressure)
  }
  // Pterostigma enclosed between the costa, first rail and its two heavy cross-veins.
  const start = h ? .794 : .765, end = start + (h ? .071 : .081);
  border += path(
      curve([loc(start, .017), loc(end, .015), loc(end - .009, .158), loc(start - .007, .166)], true),
      '#915734', '#5b4936', .39);
  border += stroke(sampled(17, t => loc(.02 + .46 * t, .006)), t => .41 + .35 * sin(t * PI), '#766142');
  border += stroke(sampled(12, t => loc(.46 + .51 * t, 0)), t => .23 + .25 * sin(PI * t), '#5e6049');
  border +=
      path(line([loc(.456, 0), loc(.472, .14), loc(.487, .26)]), 'none', '#554c35', .9 * pressure);
  border += stroke(sampled(16, t => loc(.54 + t * .19, .012)), t => .40 * sin(PI * t), '#faf6de');
  const stamp = '<g transform="' + S.matrix(cam, S.pose, 0, 0, 1, side * lift) + '">' + fill + cells +
      ribs + border + '</g>';
  return {
    defs, art: g(tag, stamp)
  }
}
function legs() {
  let art = '';
  for (const side of [1, -1])
    for (let j = 0; j < 3; j++) {
      const root = [4 - j * 4.1, side * (3.4 + j * .5), -1.8],
            knee = [5 - j * 7.1, side * (10.4 + j * 2.1), -7.2 - j * 1.9],
            heel = [14 - j * 7.4, side * (11.2 + j * .95), -13.1 - j * 1.2],
            toe = [16 - j * 7.4, side * (10 + j), -14.3 - j * 1.5];
      const pts = [root, knee, heel, toe].map(v => U(...v)), width = side > 0 ? .70 : 1;
      art += path(line(pts), 'none', '#4f4734', .87 * width);
      art += stroke([pts[0], V(pts[0], pts[1], .42), pts[1]], t => width * (1.30 - .77 * t), '#70563c');
      for (let s = 0; s < 4; s++) {
        const q = V(pts[1], pts[2], .18 + s * .18);
        art += path(line([q, [q[0] - .83, q[1] - .53]]), 'none', '#534734', .34)
      }
    }
  return g('folded-legs', art)
}
function body() {
  // Ten successively articulated abdominal tergites. Datum u=0 is the wing hinge.
  const nodes = [
    [-120, .91, 2.40], [-115, 1.51, 2.24], [-107, 1.80, 1.93], [-96, 2.17, 1.44], [-81, 2.68, .72],
    [-64, 3.05, -.12], [-47, 3.37, -.61], [-31, 3.48, -.76], [-18, 3.14, -.44], [-10, 3.90, -.11],
    [-5, 3.72, 0]
  ];
  let defs = '', seg = '', thorax = '', head = '';
  const tailpts =
      [[-123.2, 1.54], [-119.4, 1.24], [-116.2, 2.65], [-120, 3.4], [-122.1, 4.02], [-120, 2.5]];
  seg += path(curve(tailpts, true), '#594a31', ink, .37);
  for (let j = 0; j < nodes.length - 1; j++) {
    const [a, r0, c0] = nodes[j], [b, r1, c1] = nodes[j + 1], id = 'tergite-' + j;
    const form = (t, f) => {
      let rad = mix(r0, r1, t) * (.98 + .13 * sin(t * PI) - .058 * exp(-pow((t - .11) / .09, 2)));
      return [mix(a, b, t), mix(c0, c1, t) + (2 * f - 1) * rad]
    };
    const hull = [...sampled(8, s => form(s, 0)), ...sampled(8, s => form(1 - s, 1))];
    defs += gradient(id, form(.5, 0), form(.5, 1), [
      [0, '#74412e'], [.16, '#c06035'], [.37, color(vermilion, '#f6a25e', .29)], [.56, vermilion],
      [.84, '#a9452b'], [1, '#77382c']
    ]);
    seg += path(curve(hull, true), 'url(#' + id + ')', '#693e2d', .44);
    const plate = [
      form(.015, .04), form(.12, .07), form(.18, .37), form(.12, .65), form(.18, .93), form(.024, .98),
      form(.055, .53)
    ];
    seg += path(curve(plate, true), j > 6 ? '#73412b' : '#744330', 'none', 1, 'opacity=".8"');
    seg += stroke(
        sampled(8, s => form(.16 + .67 * s, .23 + .02 * cos(PI * s))), s => .12 + .42 * sin(PI * s),
        '#edaa63', .89);
    seg += stroke(sampled(6, s => form(.47 + .4 * s, .89)), s => .09 + .29 * sin(PI * s), '#793b29', .8)
  }
  defs += gradient('thoracic-lacquer', [-9, -5], [6, 6], [
    [0, '#764831'], [.25, '#a55532'], [.43, '#d67842'], [.58, '#b95734'], [.78, '#944a2f'],
    [1, '#564631']
  ]);
  thorax += path(
      'M-12.2 1.4 C-12.4 -2.3 -9.3 -5.5 -5.9 -5.9 C-3.4 -6.7 .5 -6.1 2.6 -5.2 Q6.2 -5.1 7.2 -2.1 Q8.7 1 6.3 3 Q4.2 5.7 1.2 5.6 C-3.4 7 -9.1 6.6 -12.2 1.4Z',
      'url(#thoracic-lacquer)', '#523f30', .87);
  thorax += path(
      'M-11 2 Q-7.8 -2.4 -2.2 -3.7 M-7.8 5.2 Q-4.9 -.2 1.4 -3.5 M-.4 5.5 Q1.5 1.8 6 .1', 'none',
      '#683d2a', .85);
  thorax += path('M-8.7 3.3 Q-6.2 -.5 -1.4 -2.7 M-.2 4.5 Q2.2 .6 5.7 -.5', 'none', '#e8af64', .77);
  for (const s of [-1, 1])
    for (const a of [-5.9, 1.7]) {
      thorax += ell(a, s * 4.95, 2.5, 1.4, '#866d41', 'stroke="#4e4935" stroke-width=".48"') +
          ell(a + .26, s * 5.04, 1.4, .65, '#daa467')
    }
  head += path(
      'M5.6 -2.9 Q8.2 -5.3 10.5 -3.2 L11.5 .3 9.8 4 5.8 2.8 Q7 -.4 5.6 -2.9Z', '#544832', '#453f2d',
      .56);
  for (const s of [1, -1]) {
    const id = s > 0 ? 'compound-eye-south' : 'compound-eye-north', c = [11.1, s * 3.1];
    defs += '<radialGradient id="' + id + '" cx=".33" cy=".29" r=".78">' +
        stops([[0, '#d69961'], [.32, '#bb6542'], [.65, '#a14b32'], [.91, '#6c4430'], [1, '#454532']]) +
        '</radialGradient>';
    head += ell(c[0], c[1], 4.45, 3.48, 'url(#' + id + ')', 'stroke="#50422f" stroke-width=".61"');
    for (let j = 0; j < 23; j++) {
      const th = j * 2.399, rr = Math.sqrt((j + .3) / 24);
      head += ell(
          c[0] + 3.7 * rr * cos(th), c[1] + 2.7 * rr * sin(th), .12, .10, '#f2ba7d', 'opacity=".67"')
    }
    head += ell(c[0] - .81, c[1] - .98, .67, .40, '#f3d298')
  }
  head += path(
              'M11.1 -1.4 Q13.2 -2.6 15.45 -1.4 Q17.0 .2 15.1 1.9 Q13.1 2.7 11.2 1.4Z', '#c99453',
              '#714e32', .45) +
      ell(10.8, 0, .8, .54, '#453b27');
  for (const s of [-1, 1])
    head += path(curve([[13.2, s * .9], [15.4, s * 2], [16.9, s * 2.25]]), 'none', '#554331', .52);
  const m = S.matrix(cam, S.pose, 0, 0);
  return {
    defs,
        art: '<g transform="' + m + '">' + g('segmented-abdomen', seg) +
        g('thorax-and-hinges', thorax) + g('head-and-compound-eyes', head) + '</g>'
  }
}
function makeFly() {
  const parts = [wing(true, 1), wing(false, 1), wing(true, -1), wing(false, -1)], b = body();
  return {
    defs: parts.map(w => w.defs).join('') + b.defs,
        art: g('ascending-dragonfly', legs() + parts.map(w => w.art).join('') + b.art)
  }
}
module.exports = {makeFly};
