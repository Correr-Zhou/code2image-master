const {Plate, ink, paper, add, mul, sub, mix, unit, norm, clamp, sample, seed, coords} =
    require('./native.cjs');
const {project, cloth, crew, boat, boomAt, mastFoot, mastTop} = require('./geometry.cjs');
const {person} = require('./figures.cjs');
const P = require('./parameters.json');
const surfaces = require('./surfaces.cjs'), work = require('./boatwork.cjs');
const sin = Math.sin, pi = Math.PI, abs = Math.abs;
function draw(detailed = false) {
  const d = new Plate(), p = project(P.camera), rng = seed(P.cutSeed);
  const wp = (pts, c = ink) => d.poly(pts.map(p), c);
  const wl = (pts, w, c = ink) => d.stroke(pts.map(p), w, c);
  const wr = (pts, w, c = ink) => d.ribbon(pts.map(p), w, c);
  const S = (u, v) => p(cloth(u, v, P.windPressure));
  // The perimeter is the (slightly uneven) edge of the printing block.
  const edge = (a, b, n, amp) => sample(n, t => {
    let q = mix(a, b, t);
    const nrm = norm(unit(sub(b, a)));
    return add(q, mul(nrm, (rng() - .5) * amp));
  });
  const outline = edge([0, 0], [1280, 0], 170, 2)
                      .concat(
                          edge([1280, 0], [1280, 720], 91, 2), edge([1280, 720], [0, 720], 170, 2),
                          edge([0, 720], [0, 0], 91, 2));
  d.def.push('<clipPath id="plate-limit"><path d="M' + outline.map(coords).join('L') + 'Z"/></clipPath>');
  d.put('<g transform="translate(23 18) scale(.9640625 .95)" clip-path="url(#plate-limit)">');
  d.group('weather');
  d.path('M-5 -8L689 -8Q579 2 521 22Q422 56 350 62Q241 66 172 102Q109 131 14 138L-6 156Z');
  d.path('M-5 160Q94 157 166 131Q223 109 288 111Q222 123 178 147Q99 185 -5 187Z');
  if (detailed) surfaces.weather(d, rng);
  d.end();
  d.group('coast');
  d.path(
      'M-5 453Q72 445 114 448L186 433L219 434L263 425L300 428L347 440Q369 439 388 446L419 451Q480 454 524 458L864 455Q990 453 1112 451L1285 445L1285 457Q1090 459 963 460L185 463L-5 462Z');
  if (detailed) surfaces.coast(d, rng);
  d.end();
  d.group('water');
  d.path(
      'M-5 605Q155 614 237 622Q453 659 602 625Q748 595 878 605Q1030 616 1122 583Q1191 558 1285 573L1285 724L-5 724Z');
  if (detailed) surfaces.water(d, rng, P.waterChop, p);
  d.end();
  const far = sample(100, t => boat(t, 1)), near = sample(100, t => boat(t, -1)),
        bottom = sample(100, t => boat(t, -1, 'bottom'));
  d.group('working-deck');
  wp(far.concat([...near].reverse()), paper);
  wl(far, 5.3);
  // Stern transom closes the near and far sheer lines. Aft deck is a small solid plane.
  wp([far[100], near[100], boat(.88, -1), boat(.88, 1)], ink);
  for (let x of [-2.73, -2.03, 2.08, 2.86]) {
    const F = t => p([x, .58 - (x > 1 ? .77 : 1.24) * t, .746]);
    d.cut(sample(18, F), 2.7, ink);
  }
  if (detailed) work.deck(d, p, rng);
  d.end();
  d.group('standing-and-running-rigging');
  const peak = mastTop, head = cloth(.28, 0, P.windPressure);
  const fore = boat(.014, .1);
  wl([fore, peak], 2.4);
  wl([peak, boat(.95, .44)], 1.6);
  wr([mastFoot, peak], t => 11 - 6 * t);
  const upper = [-1.075, .09, 4.61];
  wl([upper, head], 3);
  wl([add(peak, [.035, .02, -.04]), [-1.10, .05, 2.97], [-1.20, .03, .86]], 1.8);
  // Lowered yard, bound obliquely to the square sail head.
  const yardA = [-1.68, .09, 3.34], yardB = [1.74, .12, 4.14];
  wr([yardA, yardB], t => 7.4 - 3.0 * t);
  d.end();
  d.group('lug-sail');
  const rim =
      sample(55, u => S(u, 0))
          .concat(sample(58, v => S(1, v)), sample(65, t => S(1 - t, 1)), sample(40, v => S(0, 1 - v)));
  d.poly(rim, paper);
  d.stroke([...rim, rim[0]], 3.9);
  // Long panels turn into the pressure pocket. The leech casts a broad ink turn on the lower return.
  for (let i = 0; i < 3; i++) {
    let a = [.037, .58, .957][i], b = [.027, .025, .043][i];
    const ps = sample(56, t => S(a, t)), qs = sample(56, t => S(a + b * sin(t * pi) ** .66, t));
    d.poly(ps.concat(qs.reverse()));
  }
  const folds = (u, v) => {
    const q = S(u, v);
    return add(q, [0, 11 * sin(pi * u) ** .7 * Math.max(0, (v - .68) / .32)]);
  };
  for (let j = 0; j < 4; j++) {
    const v = [.60, .727, .84, .95][j];
    let a = sample(72, u => folds(u, v + (.90 - v) * u ** 2 * .66 + .055 * sin(pi * u * (1.13 + j * .05))));
    let b = sample(72, u => {
      let f = .024 + .017 * j;
      return folds(
          u,
          v + (.90 - v) * u ** 2 * .66 + .055 * sin(pi * u * (1.13 + j * .05)) +
              f * Math.max(sin(pi * u), 0) ** .66);
    });
    d.poly(a.concat(b.reverse()));
  }
  // A low free bight and two diagonal scarf-like returns pile between the tack and the clew.
  const free = (u, k) => {
    const q = S(u, 1);
    return add(
        q, [3 * k * sin(pi * u), k * 14 * Math.max(sin(pi * u), 0) ** .74 * (1 + .37 * sin(2.1 * pi * u))]);
  };
  for (let j = 2; j >= 0; j--) {
    let a = sample(66, u => free(u, j - .5)), b = sample(66, u => free(u, j + .6));
    d.poly(a.concat(b.reverse()), j % 2 ? paper : ink);
  }
  if (detailed) surfaces.sail(d, S, rng, rim);
  d.end();
  d.group('boom');
  wr([boomAt(-1.92), boomAt(2.74)], t => 8.6 - 2.8 * t);
  if (detailed) work.rig(d, p, rng);
  d.end();
  d.group('crew');
  crew(P.windPressure).forEach((q, i) => person(d, p, q, i, detailed));
  d.end();
  d.group('hull');
  wp(near.concat([...bottom].reverse()));
  wl(near, 4.2);
  d.cut(near.map(p), 3.2, paper);
  function side(t, v) {
    return p(mix(boat(t, -1), boat(t, -1, 'bottom'), v));
  }
  for (let [f, w] of [[.08, 3.6], [.25, 2.4], [.55, 2.0]])
    d.cut(sample(110, t => side(.012 + .978 * t, f)), w, paper);
  if (detailed) {
    work.hull(d, side, rng);
    work.net(d, side, rng);
  }
  d.end();
  d.group('wharf-and-mooring');
  const dx = -2.95, y = -.66, h = .89, front = -3.1, left = -8;
  const top = [[left, y, h], [dx, y, h], [dx, front, h], [left, front, h]];
  const faceA = [[dx, y, h], [dx, front, h], [dx, front, h - .29], [dx, y, h - .29]],
        faceB = [[left, front, h], [dx, front, h], [dx, front, h - .29], [left, front, h - .29]];
  const timber = (x, y, b, w, lo, hi) => {
    wp([[x, y, lo], [x + w, y, lo], [x + w + b, y + .02, hi], [x + b, y + .02, hi]]);
  };
  for (let x = dx - .15; x > left; x -= 1.11) timber(x, front, 0, .17, -.43, h);
  timber(dx - .16, y, -.04, .18, -.38, h);
  wp(top, paper);
  wl([...top, top[0]], 4);
  wp(faceA);
  wp(faceB);
  for (let i = 1; i < 11; i++) {
    let x = dx - i * .38;
    wl([[x, y, h + .007], [x, front, h + .007]], 2.6);
  }
  wl([[dx, y, h - .055], [dx, front, h - .055]], 2.6, paper);
  const post = [-3.68, -2.17, 1.25];
  wl([[post[0], post[1], h], post], 17);
  const cleat = boat(.074, -1);
  cleat[2] += .035;
  const line = sample(45, t => {
    const q = mix(post, cleat, t);
    q[2] -= .075 * 4 * t * (1 - t);
    return q;
  });
  if (detailed) {
    work.wharf(d, p, rng);
    work.mooring(d, p, rng);
  } else {
    wl(line, 8.2, paper);
    wl(line, 4.3);
  }
  d.end();
  if (detailed) {
    // Sparse voids in the transferred ink. Broad areas retain the solid black plate.
    d.group('ink-transfer');
    for (let i = 0; i < 11500; i++) {
      const x = rng() * 1280, y = rng() * 720, w = .12 + rng() ** 3 * 1.14, h = .19 + rng() ** 3 * .68;
      d.poly(
          [
            [x - w, y], [x - .18 * w, y - h], [x + .79 * w, y - h * .44], [x + w, y + .42 * h],
            [x - .4 * w, y + h]
          ],
          paper);
    }
    d.end();
  }
  d.end();
  return d.doc();
}
module.exports = {draw};
