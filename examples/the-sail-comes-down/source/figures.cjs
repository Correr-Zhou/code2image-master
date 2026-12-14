const {ink, paper, add, mul, sub, unit, mix, norm, sample, coords} = require('./native.cjs');
// Section frame along a bent limb. Cross-joint normals let the cloth turn over the actual elbow/knee.
function sections(j) {
  const n1 = norm(unit(sub(j[1], j[0]))), n2 = norm(unit(sub(j[2], j[1]))), mid = unit(add(n1, n2));
  return (t, w = 0) => {
    let a, b, n;
    if (t < .5) {
      a = mix(j[0], j[1], 2 * t);
      n = unit(mix(n1, mid, 2 * t));
    } else {
      a = mix(j[1], j[2], 2 * t - 1);
      n = unit(mix(mid, n2, 2 * t - 1));
    }
    return add(a, mul(n, w));
  };
}
function person(d, p, q, index, detail) {
  const sh = p(q.shoulder), hip = p(q.hip), h = add(p(q.head), index ? [12, 0] : [-9, 2]), face = q.face;
  const arm = q.arms.map(chain => chain.map(p)), leg = q.legs.map(chain => chain.map(p)),
        feet = q.feet.map(p);
  const sect = (F, arr, col) => d.poly(arr.map(([t, w]) => F(t, w)), col);
  function cut(F, arr, w, c = paper) {
    d.cut(arr.map(([t, offset]) => F(t, offset)), w, c);
  }
  function trousers(i) {
    const F = sections(leg[i]), off = i ? 1.0 : .89;
    let outline = [
      [0, -14], [.18, -15], [.44, -12], [.5, -12.5], [.54, -10], [.78, -9], [.84, -10], [.95, -7.5], [1, 5],
      [.73, 9], [.57, 11], [.50, 14], [.43, 12], [.28, 13], [.06, 14]
    ];
    sect(F, outline.map(([t, w]) => [t, w * off]), ink);
    const e = leg[i][2], foot = feet[i], x = face;
    // Rubber sea boot, heel and upward-curled toe with an instep leading into the shin.
    const crown = [F(.71, -9.7), F(.71, 9.7)].sort((a, b) => x * (a[0] - b[0]));
    const rear = crown[0], front = crown[1];
    const pt = (anchor, dx, dy) => coords(add(anchor, [x * dx, dy]));
    d.path(
        'M' + coords(rear) + 'Q' + coords(F(.67, 0)) + ' ' + coords(front) + 'L' + pt(e, 5, -3) + 'Q' +
        pt(e, 6, 0) + ' ' + pt(foot, 12, -3) + 'Q' + pt(foot, 20, -4) + ' ' + pt(foot, 21, 0) + 'L' +
        pt(foot, 20, 3) + 'Q' + pt(foot, 8, 4) + ' ' + pt(foot, -7, 3) + 'L' + pt(foot, -9, 1) + 'L' +
        pt(e, -6, -3) + 'Z');
    if (detail) {
      cut(F, [[.08, -8], [.26, -7], [.46, -3]], 2.6);
      cut(F, [[.38, -7], [.48, -5], [.54, 4]], 2);
      cut(F, [[.58, 5], [.77, 6], [.81, 2]], 2);
      cut(F, [[.70, -9], [.73, -1], [.72, 8]], 2.15);
      d.cut(
          [mix(front, add(e, [x * 5, -3]), .22), mix(front, add(e, [x * 5, -3]), .57), add(e, [x * 3, -7])],
          1.45);
      d.cut([add(foot, [-x * 5, 1]), add(foot, [x * 9, 1.2]), add(foot, [x * 17, 0])], 1.6);
    }
  }
  function sleeve(i) {
    const F = sections(arm[i]);
    const outline = [
      [0, -12], [.12, -13.4], [.30, -10.4], [.44, -10.5], [.5, -11.3], [.62, -7.4], [.83, -6.2],
      [.88, -6.8], [.94, -6.3], [.95, 5.4], [.80, 6.3], [.64, 7.8], [.51, 11.3], [.44, 10.9], [.37, 10.4],
      [.12, 13.6], [0, 12.5]
    ];
    sect(F, outline, ink);
    if (detail) {
      cut(F, [[.06, 8], [.19, 8.3], [.34, 5.5], [.47, 7.2], [.56, 5.2]], 2.15);
      cut(F, [[.37, -4.6], [.48, -6], [.56, 1.2]], 2.1);
      cut(F, [[.55, -3], [.70, -4], [.82, -2.9]], 1.5);
      d.stroke([F(.87, -6.0), F(.89, .6), F(.88, 5.1)], 1.6, paper);
    }
  }
  function hand(i) {
    const e = p(q.hands[i]), w = arm[i][2];
    d.stroke([w, e], 7.3);
    d.put('<g transform="translate(' + coords(e) + ') scale(' + face + ' 1)">');
    // Thumb opposes the fingers at the round spar, or hooks the returning sail edge.
    if (index === 0) {
      d.path('M-5 4 Q-7 1 -5 -4 L-2 -7 Q0 -8 1 -5 Q4 -7 6 -4 L8 -1 L6 4 Q4 6 1 4 L-1 8Z');
      if (detail) d.path('M-3 -4Q-1 -6 0 -5L2 0L0 0Z M1 -4Q3 -5 3 -4L5 0L4 1Z M4 -3L5 -3L7 0L6 1Z', paper);
    } else {
      d.path('M-6 1 L-4 -4 L0 -6 L3 -13 Q5 -14 6 -12 L5 -6 L9 -7 Q11 -7 10 -4 L7 2 L2 5 L-3 5Z');
      if (detail) d.path('M0 -4L6 -7L4 -4L0 -2Z M2 0L8 -3L6 0Z', paper);
    }
    d.end();
  }
  trousers(0);
  trousers(1);
  sleeve(0);
  const up = unit(sub(sh, hip)), side = norm(up), F = (t, w) => add(mix(hip, sh, t), mul(side, w));
  // Oilskin fronts, long tail, projecting collar. The lower corners cover both trouser roots.
  sect(
      F,
      [
        [-.15, -23], [-.02, -24], [.19, -21], [.53, -17], [.78, -16], [.93, -13], [1.04, -10], [1.01, -4],
        [1.07, 5], [.96, 15], [.82, 18], [.52, 15], [.35, 19], [.13, 21], [-.12, 22], [-.18, 14], [-.15, 4],
        [-.21, -9]
      ],
      ink);
  d.poly([add(h, [-8, 6]), add(h, [8, 8]), add(sh, [7, 6]), add(sh, [-8, 7])]);
  d.put('<g transform="translate(' + coords(h) + ') scale(' + face + ' 1)">');
  d.path(
      'M-13 -7 Q-14 -17 -4 -18 Q7 -21 12 -12 L11 -5 L15 1 L12 3 L13 6 L10 7 Q10 13 4 14 L0 16 L-8 12 L-11 6Z');
  if (index === 0) {
    d.path(
        'M-15 -7 Q-15 -13 -11 -16 Q-8 -23 -1 -21 Q8 -21 11 -13 L20 -11 Q23 -10 20 -8 L10 -6 L2 -7 L-7 -4Z');
  } else {
    d.path(
        'M-14 -4 Q-17 -10 -14 -19 Q-12 -24 -16 -26 Q-9 -30 -5 -24 Q2 -24 9 -19 L13 -12 L13 -5 Q0 -9 -14 -1Z');
  }
  if (detail) {
    d.path(
        'M-11 -9 Q-2 -13 10 -10 L14 -10 Q3 -9 -9 -6Z M8 -4 L12 -3 L10 -2Z M7 5 L10 4 L9 6Z M-6 0 Q-11 -3 -10 3 L-7 7 L-8 2Z M3 12 L9 8 L7 12Z',
        paper);
    if (index === 0)
      d.path('M-11 -14L-6 -18L0 -19L-7 -16Z', paper);
    else
      d.path('M-12 -17Q-11 -20 -7 -20L-9 -16Z M-7 -16L-4 -21L-5 -15Z M-1 -15L1 -20L1 -14Z', paper);
  }
  d.end();
  if (detail) {
    sect(F, [[.91, -11], [1, -8], [.85, 7], [.77, 9], [.84, -2]], paper);
    cut(F, [[.13, -14], [.31, -12], [.49, -13], [.63, -9]], 3.8);
    cut(F, [[.01, -13], [.12, 5], [.19, 11]], 2.6);
    cut(F, [[.35, -9], [.42, -4], [.56, 1]], 2.1);
    cut(F, [[-.10, -22], [-.09, -7], [-.07, 8], [-.09, 17]], 2.1);
    if (index === 1) cut(F, [[.71, -9], [.52, -7], [.30, -5], [.09, -3]], 1.6);
  }
  sleeve(1);
  hand(0);
  hand(1);
}
module.exports = {person};
