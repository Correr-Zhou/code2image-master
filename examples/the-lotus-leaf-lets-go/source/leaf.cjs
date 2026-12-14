const S = require('./geometry.cjs'), params = require('./parameters.json');
const {cam, P, F, K, blade, foldPath, lowerCoat} = require('./painting.cjs');
const {stroke, bell, smooth} = require('./brush.cjs');
const {sin, cos, PI, exp, pow, abs, hypot} = Math;
const {
  color,
  wrap,
  clamp,
  mix,
  V,
  add,
  sub,
  unit,
  dot,
  cross,
  curve,
  line,
  ell,
  g,
  gradient,
  path,
  sampled,
  fmt
} = S;
const p = params.pigments, N = S.N,
      ribs =
          [0, 2.68, 4.8, 7.12, 10.18, 12.8, 15.45, 17.3, 19.5, 21.5, 23.5, 25.85, 28.60, 31.15, 32.86];
// Slight arcing and gathering of the primary ribs as they rise out of the peltate insertion.
const rib = (i, r) => ribs[i] +
    (.27 * sin(i * 2.76 + .6) * sin(PI * r) + .08 * sin(i + r * PI * 2) * sin(PI * r)) *
        (i === 14 ? .55 : 1);
function polar(i, u, r) {
  let a = rib(i, r), b = rib((i + 1) % ribs.length, r) + (i === ribs.length - 1 ? N : 0);
  return mix(a, b, u)
}
function at(i, u, r) {
  return F(polar(i, u, r), r)
}
const radial = (t, c) => Math.min(abs(wrap(t, N) - c), N - abs(wrap(t, N) - c));
function coat(i, u, r) {
  let t = polar(i, u, r), a = t * 2 * PI / N;
  const nr = unit(cross(
      sub(S.leaf(t + .13, r + .001), S.leaf(t - .13, r + .001)),
      sub(S.leaf(t, r + .022), S.leaf(t, r - .022))));
  const lambert = clamp(abs(dot(nr, S.sun)));
  const weave = .11 * sin(11 * a + 1.4 * r) + .09 * cos(17 * a - 3 * r) + .07 * cos(4 * a - r);
  const gradual = (.46 + .19 * sin(a * 3 + .6) + .13 * cos(7 * a + 2 * r) + weave);
  const saddle = pow(sin(PI * clamp(u)), .78);
  const channel = .19 * bell(u, .17, .24) * (1 + .47 * sin(i * 1.9)) - .22 * bell(u, .83, .19);
  const az =
      clamp(.36 + .17 * cos(3 * a + .27) - .18 * cos(2 * a - 3 * r) + .12 * sin(5 * a - 1.5 * r));
  let c = color(p.malachite, p.azurite, az);
  const light = clamp(
      gradual * .44 + channel * (.24 + .76 * r) + .13 * lambert + .13 * cos(1.8 * a + .5) +
      .14 * (1 - r) - .04 * saddle);
  c = color(c, '#c4c697', light * .92);
  const dark = clamp(
      .17 + .13 * cos(5 * a - 2 * r) + .12 * (1 - lambert) + .20 * bell(u, .76, .27) * r - .13 * light +
      .2 * bell(t, 30.3, 1.6));
  c = color(c, '#123f46', dark);
  // Local horizons of cool stone green and thin, warming washes along lit scallops.
  const bloom = (bell(t, 22, 2.3) * .23 + bell(t, 26.8, 1.1) * .47 + bell(t, 18.3, 2) * .39 +
                 bell(t, 4.0, 2.8) * .23) *
      smooth((r - .58) / .42);
  c = color(c, p.greenEarth, bloom);
  c = color(
      c, '#53a599',
      .23 * bell(t, 29, 3.5) * bell(r, .79, .19) + .20 * bell(t, 2.4, 1.4) * bell(r, .62, .25));
  c = color(c, '#c0bb82', .17 * bell(r, .14, .14));
  const pools = .38 * bell(t, 30.0, 1.78) * bell(r, .80, .33) +
      .36 * bell(t, 22.1, .9) * bell(r, .77, .31) + .30 * bell(t, 2.1, 1.53) * bell(r, .75, .35) +
      .25 * bell(t, 25.6, 1.12) * bell(r, .56, .42);
  c = color(c, '#104c51', pools);
  c = color(c, '#7fa782', .24 * bell(t, 27.15, 1.15) * bell(r, .8, .30));
  return c
}
function gradedBlade() {
  let defs = '', paint = '';
  const radialSamples = [.004, .115, .27, .46, .64, .8, .91, .966, 1];
  for (let i = 0; i < ribs.length; i++) {
    const n = 54, part = [];
    for (let k = 0; k < n; k++) {
      const u = (k + .5) / n, a = Math.max(0, (k - .11) / n), b = Math.min(1.001, (k + 1.13) / n);
      const id = 'wash-' + i + '-' + k, end = at(i, u, 1);
      defs += gradient(id, at(i, u, 0), end, radialSamples.map(r => [r, coat(i, u, r)]));
      let points = [
        ...sampled(15, s => at(i, a, s)), at(i, (a + b) / 2, 1), ...sampled(15, s => at(i, b, 1 - s))
      ];
      part.push(path(line(points, true), 'url(#' + id + ')', 'url(#' + id + ')', .22))
    }
    paint += g('tonal-sector-' + i, part.join(''))
  }
  return {
    defs, art: g('graded-mineral-washes', paint, 'clip-path="url(#blade-clip)"')
  }
}
function veins() {
  const rand = S.rng(params.seed + 84);
  let second = '', minor = '', etched = '', ridges = '';
  for (let i = 0; i < ribs.length; i++) {
    // Primary line starts on the wall of the navel and nearly vanishes at the rim.
    const distal = i === 13 || i === 14, start = i === 13 ? .37 : i === 14 ? .56 : .019;
    const root = i === 13 ? 12 : 0;
    const main = sampled(54, s => {
      const r = mix(start, .996, s), q = at(i, 0, r);
      if (!distal) return q;
      const parent = at(root, 0, r), turn = smooth(s / .64);
      const b = V(parent, q, turn);
      b[1] += (i === 13 ? -6.5 : 4.8) * sin(PI * s);
      return b
    });
    const w = (1.03 + .64 * rand()) * (distal ? .58 : 1), warm = rand() > .7;
    const inkWidth = t => w * (.13 + 1.05 * pow(1 - t, .64)) * (distal ? .93 : 1);
    ridges += stroke(main, inkWidth, warm ? '#6c7b5d' : '#28564d', distal ? .66 : .87);
    ridges += stroke(
        main.map((q, k) => [q[0] - .46 * (1 - .66 * k / 54), q[1] - .60 * (1 - .66 * k / 54)]),
        t => w * (.14 + .66 * pow(1 - t, .79)),
        distal   ? '#b3b695' :
            warm ? '#d1c99c' :
                   '#c3c7a1',
        distal ? .74 : .90);
    for (const side of [0, 1]) {
      const dir = side === 0 ? 1 : -1, levels = [], limit = side === 0 ? .53 : .47;
      let r = (distal ? start + .15 : .105) + .066 * rand();
      while (r < .94) {
        let spread = (.12 + .13 * rand()) * (1 - r * .36), endR = Math.min(.991, r + spread),
            u = limit * (.84 + .42 * rand());
        const rr = r, lift = .025 * (rand() - .27);
        const branch = t => {
          const f = pow(t, 1.18), v = side + dir * u * (f + .04 * sin(t * PI * 2) * sin(PI * t));
          return [v, mix(rr, endR, t) + lift * sin(PI * t)]
        };
        const pts = sampled(15, t => at(i, ...branch(t)));
        const sw = (.67 + .30 * rand()) * (.68 + .32 * rr);
        second += stroke(pts, t => sw * (1 - .84 * t), '#c4cb9e', .57 + .11 * rand());
        second +=
            stroke(pts.map(q => [q[0] + .32, q[1] + .46]), t => sw * (.52 - .46 * t), '#234d46', .50);
        for (let k = 0; k < 4; k++) {
          const start = .19 + k * .17 + rand() * .04, uv = branch(start), mult = (k % 2 ? 1 : -1);
          const end = [
            uv[0] + dir * (.075 + .07 * rand()), uv[1] + (.03 + .035 * rand()) * (mult > 0 ? 1 : .34)
          ];
          const twig = sampled(
              8, t => at(i, mix(uv[0], end[0], t) + dir * .015 * sin(PI * t), mix(uv[1], end[1], t)));
          minor += stroke(twig, t => .40 * (1 - t * .86), '#c6c99e', .46)
        }
        levels.push(branch);
        r += .107 + rand() * .055;
      }
      // Fine transverse anastomoses link neighboring lateral veins in uneven meshes.
      for (let l = 1; l < levels.length; l++) {
        const prev = levels[l - 1], next = levels[l];
        const n = 3 + Math.floor(rand() * 3);
        for (let j = 1; j <= n; j++) {
          let z = j / (n + 1) + .03 * (rand() - .5), a = prev(z),
              b = next(clamp(z - .13 + .09 * rand()));
          const wav = (.045 + .04 * rand()) * dir;
          let pts = sampled(
              10,
              t =>
                  at(i, mix(a[0], b[0], t) + wav * sin(PI * t),
                     mix(a[1], b[1], t) + .003 * sin(PI * 2 * t)));
          etched += stroke(pts, t => .32 * (.62 + .38 * sin(PI * t)), '#c3c89c', .27 + rand() * .15)
        }
      }
    }
  }
  return g(
      'leaf-venation',
      g('fine-anastomoses', etched) + g('tertiary-forks', minor) + g('branch-veins', second) +
          g('primary-veins', ridges),
      'clip-path="url(#blade-clip)"')
}
// Fine flecks follow selected desiccated edge sections and veined fields, leaving other areas open.
function deposits() {
  const rand = S.rng(params.seed + 42);
  let dots = '', margins = '', lines = '';
  const patches = [
    [20.15, .94, .54, .033], [22.73, .976, .91, .022], [23.39, .977, .43, .02], [26.96, .92, .54, .055],
    [27.02, .984, .6, .018], [29.02, .96, 1.1, .03], [31.21, .97, .32, .03], [19.1, .84, .9, .05],
    [3.9, .95, 1, .04], [12.2, .76, .42, .04]
  ];
  for (const [t, r, bt, br] of patches) {
    // Isolated ochre islands on the blade merge into worn and browned rim deposits.
    for (let j = 0; j < 140; j++) {
      const a = 2 * PI * rand(), v = Math.sqrt(rand()) * (.7 + .3 * rand()), tt = t + bt * cos(a) * v,
            rr = clamp(r + br * sin(a) * v, .02, .998);
      const q = F(tt, rr), scale = (.18 + pow(rand(), 4) * 1.65) * (.45 + v * .4);
      dots +=
          ell(q[0], q[1], scale * 1.45, scale,
              ['#ad9d64', '#cab783', '#7f7d52', '#d1c595', '#826f4d'][j % 5],
              'opacity="' + fmt(.22 + rand() * .37) + '"')
    }
  }
  for (let j = 0; j < 190; j++) {
    const t = rand() * N, len = .02 + pow(rand(), 1.8) * .51;
    const ps = sampled(8, k => F(t + k * len, 1 - .0009 * pow(sin(PI * k), 2)));
    margins += stroke(
        ps, z => (.32 + 1.15 * sin(PI * z)) * Math.min(1, z * 16, (1 - z) * 16),
        ['#baac7d', '#8e8160', '#d7c394', '#626f51'][j % 4], .81);
  }
  for (let j = 0; j < 1850; j++) {
    const i = Math.floor(rand() * ribs.length), u = rand(), r = Math.sqrt(rand()),
          l = (.005 + pow(rand(), 2) * .056);
    const a = sampled(5, s => at(i, u + .017 * sin(s * PI + j) * s, clamp(r + l * s, .008, .999)));
    lines +=
        stroke(a, s => (.09 + sin(PI * s) * .19), j % 3 ? '#c4c29a' : '#0a4745', .13 + .14 * rand());
  }
  return g('pigment-deposits', lines + dots + margins, 'clip-path="url(#blade-clip)"')
}
function umbilicus() {
  const q = F(0, 0), r = S.rng(params.seed + 4), cx = q[0], cy = q[1];
  let art = '';
  const outline = (scale) => sampled(35, t => {
    const a = 2 * PI * t, k = 1 + .1 * sin(5 * a) + .06 * cos(8 * a + .6);
    return [cx + 5.1 * scale * cos(a) * k, cy + 3.4 * scale * sin(a) * k]
  });
  art += path(curve(outline(1.15).slice(0, -1), true), '#778362', '#547760', .45);
  art += path(curve(outline(.82).slice(0, -1), true), '#b7b28c', '#7f896a', .41);
  art += ell(cx - .45, cy - .12, 2.1, 1.44, '#929b73') + ell(cx - .75, cy - .6, .87, .45, '#d6caa4');
  for (let i = 0; i < 22; i++) {
    let a = r() * PI * 2, s = 4 + r() * 1.7;
    art += ell(cx + cos(a) * s, cy + sin(a) * s * .67, .18 + r() * .25, .22, '#707a58')
  }
  return g('petiole-insertion', art)
}
function reverse() {
  let defs = '', art = '', v = '', retrace = '';
  const lo = -2.55, hi = 5.75, n = 292;
  // A cross-fold wash is recalculated down the length of the curved margin.
  for (let j = 0; j < n; j++) {
    const a = mix(lo, hi, (j - .12) / n), b = mix(lo, hi, (j + 1.12) / n), t = (a + b) / 2;
    const s = (t - lo) / (hi - lo);
    const d = 'turn-tone-' + j,
          lit = clamp(.49 + .28 * sin(PI * (s * 3.4 - .25)) + .09 * sin(PI * s * 5)),
          rose = .2 * bell(s, .43, .24) + .17 * bell(s, .05, .14);
    const tea = color('#a5a47a', '#b9ae7d', rose + .22), sage = color('#667d68', '#9ba17a', lit);
    defs += gradient(d, K(t, 0), K(t, 1), [
      [0, color(tea, '#776947', .39)], [.07, color(tea, '#d2bc89', .44)],
      [.31, color('#bec198', '#d9cba2', lit)], [.61, color('#aab895', '#c7ba8c', rose)], [.91, sage],
      [1, color(sage, '#686e50', .27)]
    ]);
    const pts = [...sampled(7, k => K(a, k)), ...sampled(7, k => K(b, 1 - k))];
    art += path(line(pts, true), 'url(#' + d + ')', 'url(#' + d + ')', .24);
  }
  const r = S.rng(params.seed + 103);
  for (let j = 0; j < 66; j++) {
    const t = mix(lo + .10, hi - .15, (j + r() * .58) / 66), wid = .24 + .4 * r(),
          off = .08 + .17 * r(), start = .06 + .13 * r(), len = .44 + r() * .40;
    const pts = sampled(13, s => K(t + off * (1 - s) * sin(s * PI * .74), start + len * s));
    v += stroke(pts, s => wid * (.1 + .75 * sin((.12 + s * .77) * PI)), '#758269', .33 + .19 * r());
    if (j % 3 === 0)
      v += stroke(
          sampled(8, s => K(t + off * (.49 + s * .39), .43 + .47 * s)), s => .38 * (1 - s * .89),
          '#818b6b', .47)
  }
  retrace += stroke(
      sampled(130, s => K(mix(lo, hi, s), 1)), s => .22 + .69 * sin(PI * s) * (.59 + .4 * cos(s * 14)),
      '#425942', .87);
  retrace += stroke(
      sampled(130, s => K(mix(lo, hi, s), 0)), s => .27 + .79 * sin(PI * s) * (.75 + .25 * cos(s * 13)),
      '#5b6144', .94);
  return {
    defs,
        art:
            g('upturned-margin',
              path(foldPath, p.reverse, '#5c7358', .86) +
                  g('reverse-washes', art, 'clip-path="url(#turn-clip)"') + v + retrace)
  }
}
function makeLeaf() {
  const coat = gradedBlade(), fold = reverse();
  let outer = '', r = S.rng(811);
  for (let t = 0; t < N; t += .4 + r() * .66) {
    const len = .12 + .43 * r();
    outer += stroke(
        sampled(13, s => F(t + s * len, 1)), s => .08 + .85 * pow(sin(PI * s), .66), '#33483c',
        .48 + r() * .4)
  }
  return {
    defs: coat.defs + fold.defs,
        art: g(
            'lotus',
            lowerCoat() + g('contour-underdrawing', path(blade, p.malachite, p.ink, 1.53)) + coat.art +
                deposits() + veins() + umbilicus() + g('selective-rim-ink', outer) + fold.art)
  }
}
module.exports = {makeLeaf};
