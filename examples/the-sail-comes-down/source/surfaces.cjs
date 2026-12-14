const {ink, paper, add, mul, mix, unit, sub, norm, clamp, sample, coords} = require('./native.cjs');
const {boat} = require('./geometry.cjs');
const pi = Math.PI, sin = Math.sin;
function clip(d, id, polygon) {
  d.def.push('<clipPath id="' + id + '"><path d="M' + polygon.map(coords).join('L') + 'Z"/></clipPath>');
  d.put('<g clip-path="url(#' + id + ')">');
}
function cubic(a, b, c, e, t) {
  let m = 1 - t;
  return a.map((q, i) => q * m ** 3 + 3 * b[i] * m * m * t + 3 * c[i] * m * t * t + e[i] * t ** 3);
}
function arc(d, points, w, color = ink, bias = .74) {
  const len = points.reduce(
      (s, q, i) => s + (i ? Math.hypot(q[0] - points[i - 1][0], q[1] - points[i - 1][1]) : 0), 0);
  d.cut(sample(clamp(Math.ceil(len / 5), 10, 100), t => cubic(...points, t)), w, color, bias);
}
function weather(d, r) {
  // Troughs of light carved along three overlapping cloud trains.
  for (let j = 0; j < 32; j++) {
    const y = 112 - j * 4.7, x0 = -65 + r() * 68, x1 = 270 + j * 10 + r() * 163;
    const phase = r() * 2;
    const pts = sample(90, t => {
      let x = x0 + (x1 - x0) * t;
      return [x, y - .13 * x - 17 * sin(x / 89 + j * .06) + 5 * Math.cos(x / 55 + phase) + .73 * sin(x / 7 + j)];
    });
    d.cut(pts, 1.0 + r() * 4.4, paper, .64);
  }
  for (let j = 0; j < 24; j++) {
    let x = -48 + r() * 49, x1 = 250 + r() * 225;
    let y = 141 + j * 2.65;
    const pts = sample(80, t => {
      let a = x + (x1 - x) * t;
      return [a, y - .20 * a - 12 * sin((a + 20) / 67 + j * .04) + .76 * sin(a / 5.7 + j)];
    });
    d.cut(pts, 1.0 + r() * 2.8, ink, .58);
  }
  const swipes = [
    [[-20, 231], [147, 231], [198, 165], [376, 149], 7.7],
    [[18, 222], [151, 214], [203, 175], [267, 165], 3.5],
    [[91, 221], [213, 196], [253, 158], [390, 149], 3.8],
    [[155, 220], [244, 201], [301, 163], [412, 159], 2.3],
    [[-41, 248], [47, 248], [90, 233], [133, 224], 4.5],
    [[259, 132], [334, 120], [415, 128], [470, 94], 5.5],
    [[297, 136], [382, 118], [420, 125], [462, 110], 2.1],
    [[319, 103], [390, 77], [449, 91], [521, 50], 3.6], [[398, 72], [470, 55], [504, 54], [553, 28], 2.0]
  ];
  for (const [a, b, c, e, w] of swipes) arc(d, [a, b, c, e], w);
  // A few detached high shreds continue the storm's direction over open water.
  arc(d, [[984, 86], [1086, 78], [1161, 41], [1288, 43]], 5.8);
  arc(d, [[1064, 95], [1127, 83], [1201, 48], [1288, 54]], 2.2);
  arc(d, [[1149, 83], [1200, 68], [1255, 67], [1290, 66]], 2.2);
}
function coast(d, r) {
  // Weather-side sheds and a breakwater lie below the distant ridge; their roofs share its value.
  const ridge = x => 449 - 17 * Math.exp(-((x - 250) ** 2) / 15500) + 3.1 * sin(x / 44);
  for (let i = 0; i < 110; i++) {
    const x = -12 + r() * 373, w = 2 + r() * 8, h = 1.5 + r() * 7, y = ridge(x);
    d.poly([
      [x - w, y + 2], [x - w * .6, y - h * .64], [x - w * .3, y - h * .42], [x, y - h],
      [x + .27 * w, y - h * .48], [x + .55 * w, y - .7 * h], [x + w, y + 4]
    ]);
  }
  for (const [x, y, s] of [[65, 447, .8], [100, 447, .63], [207, 443, .56]]) {
    d.put('<g transform="translate(' + x + ' ' + y + ') scale(' + s + ')">');
    d.path('M-4 -12L8 -24L44 -22L53 -9L49 -9L49 1L0 1L0 -11Z');
    d.path('M2 -11L8 -19L15 -10L15 0L2 1Z M21 -8L27 -8L27 -5L21 -5Z', paper);
    d.end();
  }
  for (let i = 0; i < 12; i++) {
    const x = 1120 + i * 10, y = 451 - i * .3;
    d.poly([[x, y + 2], [x + 1.2, y - 5 - r() * 2], [x + 2.6, y - 6], [x + 2.6, y + 1]]);
  }
  arc(d, [[1098, 451], [1158, 447], [1199, 447], [1244, 446]], 2.4);
}
function water(d, r, chop, project) {
  function mark(x, y, w, a, h, c) {
    const lean = r() * .16 + .15;
    const ps = sample(Math.max(12, Math.min(58, Math.ceil(w / 4))), t => {
      const crest = sin(t * 2 * pi - lean) * .35 + sin(t * pi + .14) * .62;
      return [x + t * w, y + a * (crest + .11 * sin(3 * pi * t)) + sin(t * 7.7 * pi + .7) * a * .035];
    });
    d.cut(ps, h, c, .72);
  }
  // Fine parallel breezelines aggregate into patches, growing with distance from the horizon.
  for (let band = 0; band < 15; band++) {
    const y = 461 + band * 6.6 + band * band * .26;
    for (let j = 0; j < 10; j++) {
      let x = r() * 1430 - 120, w = (16 + r() ** 1.7 * 107) * (1 + band * .021);
      if (x > 315 && x < 1010 && y > 500) continue;
      mark(
          x, y + (r() - .5) * (3 + band * .4), w, (r() - .64) * (1 + band * .42) * chop,
          .6 + r() * 1.7 + band * .10, ink);
    }
  }
  // Creased black shoals over the paper face of a wave.
  for (const [x, y, w, a, h] of [
           [-38, 559, 194, -7, 7], [42, 542, 190, -3, 4], [37, 579, 249, -8, 8], [1041, 532, 288, -13, 8],
           [1110, 544, 190, -9, 6], [1082, 558, 238, -14, 7], [954, 579, 248, -12, 9]]) {
    mark(x, y, w, a * chop, h, ink);
    for (let k = 1; k <= 3; k++)
      mark(x + k * 11, y + k * 4, w * (1 - .11 * k), a * .82 * chop, 1.3 + .5 * k, ink);
  }
  // Long reserve curls travelling through the dark foreground water. They occupy storms of uneven gaps.
  for (let band = 0; band < 13; band++) {
    let y = 576 + band * 12;
    let start = -(r() * 160);
    while (start < 1280) {
      let w = 48 + r() ** .75 * 252, at = y + (r() - .5) * 19;
      let a = -(3 + r() * 12) * chop;
      mark(start, at, w, a, 1.8 + r() ** 1.4 * 7.2, paper);
      if (r() > .36)
        mark(start + w * .14, at + 4 + r() * 5, w * (.27 + r() * .43), a * .6, 1.5 + r() * 2.3, paper);
      start += w * (.62 + r() * .69) + r() * 53;
    }
  }
  // Broken reflections directly below the black hull's waterline.
  for (let k = 0; k < 5; k++) {
    const lo = .06 + r() * .2, hi = .85 + r() * .12;
    const ps = sample(105, t => {
      const q = project(boat(lo + (hi - lo) * t, -1, 'bottom'));
      return [q[0] + (r() - .5) * 2, q[1] + k * 6 + 4 + 2.5 * sin(t * 9 + k)];
    });
    d.cut(ps, 3.2 + k * .8, k === 2 || k === 4 ? paper : ink);
  }
}
function sail(d, S, r, rim) {
  clip(d, 'canvas-cuts', rim);
  // The turned luff is thickest below the head; the narrow cut thins away toward the foot.
  const shift = v => .072 + .13 * sin(pi * v) ** .7 + .028 * sin(2.1 * pi * v);
  const l = sample(100, t => S(0, t)), b = sample(100, t => S(shift(t) * (1 - t * .73), t));
  d.poly(l.concat(b.reverse()));
  for (let i = 0; i < 18; i++) {
    const u0 = .014 + i * .011, v0 = .024 + r() * .074, v1 = .45 + r() * .44;
    const v = t => v0 + (v1 - v0) * t;
    const ps = sample(48, t => S(u0 + .055 * sin(pi * v(t)) - (.034 + .015 * i / 18) * t, v(t)));
    d.cut(ps, (.8 + r() * 1.65) * (i < 9 ? 1.25 : 1), i < 11 ? paper : ink, .8);
  }
  // Leech turns away beyond the brightest belly. Soft, cross-panel arcs build a curved, broken selvedge.
  const r0 = sample(72, t => S(1, t)), r1 = sample(72, t => S(1 - (.011 + .045 * sin(pi * t) ** .77), t));
  d.poly(r0.concat(r1.reverse()));
  for (let i = 0; i < 20; i++) {
    const u = .998 - i * .0043, va = .009 + r() * .14, vb = .42 + r() * .45;
    let pts = sample(60, t => {
      const v = va + (vb - va) * t;
      return S(u - .023 * sin(v * pi) * (1 + .6 * t), v);
    });
    d.cut(pts, .75 + r() * 1.6, i < 8 ? paper : ink);
  }
  // Felled seams follow the loaded spherical panel. Short parallel bites mark the sewing through the hem.
  for (let si = 0; si < 3; si++) {
    let u = [.252, .578, .805][si];
    let a = sample(75, t => S(u + .008 * sin(1.5 * pi * t), .017 + t * .90));
    d.cut(a, si === 1 ? 2.1 : 1.3, ink, .27);
    for (let k = 0; k < 31; k++) {
      let v = .035 + k * .028, u0 = u + .008 * sin(v * 1.5 * pi) + .005;
      d.cut([S(u0, v), S(u0 + .002, v + .004), S(u0 + .0004, v + .011)], .74, ink, .45);
    }
  }
  // Shallow tension creases are grouped by their anchors. The middle of the membrane stays light.
  for (const [u0, v0, u1, v1, count] of [
           [.065, .15, .38, .415, 3], [.13, .55, .52, .666, 4], [.67, .42, .972, .32, 3],
           [.45, .65, .98, .73, 5]]) {
    for (let j = 0; j < count; j++) {
      let begin = .035 + r() * .18, finish = .84 + r() * .15;
      let pts = sample(56, t => {
        let k = begin + (finish - begin) * t;
        return S(
            u0 + (u1 - u0) * k, v0 + (v1 - v0) * k + (.055 + .011 * j) * sin(pi * k) + .013 * j * (1 - k));
      });
      d.cut(pts, .7 + r() * 1.37, ink);
    }
  }
  // Reef nettles emerge through small reinforcing tabs. Their tails blow off the canvas.
  for (let u of [.246, .463, .708, .846]) {
    const q = S(u, .59 + .027 * sin(u * 4)), w = 1.4;
    d.poly([add(q, [-2, -1]), add(q, [1, -2.4]), add(q, [3, .6]), add(q, [1.3, 2.2])]);
    arc(d, [add(q, [1, 0]), add(q, [3, 7]), add(q, [2, 15]), add(q, [8, 20 - 4 * u])], w);
    arc(d, [q, add(q, [6, 4]), add(q, [6, 10]), add(q, [12, 12])], .98);
  }
  // A double hand-sewn reinforcement at the peak, pierced for the cringle.
  const tri = [S(.735, .010), S(.993, .01), S(.995, .255)];
  d.stroke(tri, 1.8);
  d.stroke([S(.75, .023), S(.979, .022), S(.984, .224)], 1.05);
  const patch = (u, v, w, h) => {
    const pp = [[u, v], [u + w, v + .015], [u + w + .013, v + h], [u - .01, v + h - .014], [u, v]];
    d.stroke(pp.map(q => S(...q)), 1.2);
    for (let k = 0; k < 8; k++)
      d.stroke([S(u + k * w / 8, v + .007), S(u + k * w / 8 + .003, v + .016)], .85);
  };
  patch(.38, .355, .092, .083);
  // Broad corner reinforcement at the clew frames the return of the sail around the hands.
  const fan = S(.987, .975);
  for (let i = 0; i < 8; i++) {
    const a = S(.41 + .039 * i, .68 + .031 * i);
    arc(d, [a, mix(a, fan, .4).map((x, j) => j ? x + 18 : x), add(fan, [-34 + 3 * i, 7 - 2 * i]), fan],
        1.4 + i * .38);
  }
  d.end();
}
function chainGrain(d, from, to, count, w, color, r) {
  const delta = sub(to, from), n = norm(unit(delta));
  for (let i = 0; i < count; i++) {
    const t0 = r() * .94, t1 = Math.min(.99, t0 + .030 + r() * .32), offset = (r() - .5) * w;
    const a = add(mix(from, to, t0), mul(n, offset)),
          b = add(mix(from, to, t1), mul(n, offset + (r() - .5) * 1.7));
    arc(d, [a, mix(a, b, .22), add(mix(a, b, .72), mul(n, .85)), b], .6 + r() * 1.4, color);
  }
}
module.exports = {
  arc,
  clip,
  weather,
  coast,
  water,
  sail,
  chainGrain
};
