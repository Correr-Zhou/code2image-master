// Room fittings and lithographic surface plates. No external images or fonts.
const {pt, fmt, D, poly, line, group, add, sub, mul, lerp, spline} = require('./geometry.cjs');
function rng(seed) {
  return () => {
    seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
    return seed / 4294967296;
  };
}
function paper(seed, strength) {
  const rand = rng(seed), w = 121, h = 103, dots = [[], [], []];
  for (let i = 0; i < 2500; i++) {
    const x = rand() * w, y = rand() * h, r = .1 + .57 * rand() ** 2, dx = (rand() - .2) * .31,
          v = r * (.54 + rand() * .49);
    dots[i % 3].push(
        'M' + fmt(x - r) + ' ' + fmt(y) + 'q' + pt([r + dx, -2 * v]) + ' ' + pt([2 * r, .06]) +
        'q' + pt([-r + dx, 2 * v]) + ' ' + pt([-2 * r, -.06]) + 'Z');
  }
  let wisps = '';
  for (let j = 0; j < 32; j++) {
    const x = rand() * w, y = rand() * h;
    wisps += 'M' + pt([x, y]) + 'q' + pt([1.3, -.3]) + ' ' + pt([1.8 + rand() * 1.8, -.2]);
  }
  return `<pattern id="tooth" patternUnits="userSpaceOnUse" width="${w}" height="${h}">${
      dots.map(
              (d, i) =>
                  D(d.join(''), ['#6b3e34', '#fff4d7', '#67383c'][i],
                    `opacity="${fmt(strength * [.36, .72, .17][i])}"`))
          .join('')}${
      D(wisps, 'none', 'stroke="#fff3d7" stroke-width=".34" opacity=".32"')}</pattern>`;
}
function edging(wp, project) {
  const x0 = -7, x1 = -2.36, y = .182, z = 1;
  const far = project([x0, y, z]), end = project([x1, y, z]);
  const lower = add(end, [0, 3.7]), hi = add(end, [0, -4.0]);
  const nodes = [];
  const cast = p => {
    const g = require('./geometry.cjs');
    return project(g.castWorld(p));
  };
  const c0 = cast([x0, y, z]), c1 = cast([x1, y, z]);
  nodes.push(line(c0, c1, '#cb9b79', 7.2));
  for (const x of [-3.55, -2.60]) {
    const back = wp(x, .85), lo = project([x, .17, .89]), at = project([x, .17, z]);
    const br =
        D('M' + pt(back) + 'Q' + pt(add(lo, [0, 1.1])) + ' ' + pt(lo) + 'Q' +
              pt(add(at, [-.8, 3.5])) + ' ' + pt(at),
          'none', 'stroke="#76534e" stroke-width="3.8" stroke-linecap="round"');
    nodes.push(
        D('M' + pt(add(back, [-3, 6])) + 'q-2 -2 -1 -12q3 -4 7 1l0 10q-2 4 -6 1Z', '#8f6a58'), br);
    nodes.push(`<circle cx="${fmt(back[0])}" cy="${fmt(back[1] + 3.5)}" r=".81" fill="#d9ac83"/>`);
  }
  nodes.push(poly([add(far, [0, 3.6]), lower, hi, add(far, [0, -3.8])], '#805143'));
  nodes.push(line(add(far, [0, -2.8]), add(end, [0, -2.8]), '#c98b60', 2.2));
  nodes.push(line(add(far, [0, .2]), add(end, [0, .2]), '#966240', .85));
  nodes.push(`<ellipse cx="${fmt(end[0])}" cy="${
      fmt(end[1])}" rx="1.95" ry="3.85" fill="#774b40" transform="rotate(7 ${pt(end)})"/>`);
  // One discarded pair of soft shoes on the far end of the barre.
  const base = project([-2.88, y, z]);
  const shoes = `<g transform="translate(${pt(base)}) rotate(6)">
 <path d="M-5 -4 Q-9 1 -4 10 L-12 38 M-5 0 Q1 13 -8 37 M-2 -3 Q1 6 -1 13 L6 47 M0 -4 Q5 1 3 13 L10 45" fill="none" stroke="#a27662" stroke-width="1.45"/>
 <path d="M-13 33 Q-17 36 -18 42 C-17 47 -23 55 -24 61 Q-25 68 -19 68 C-12 68 -12 59 -9 52 Q-4 42 -6 37 Q-8 32 -13 33Z" fill="#ab806c"/>
 <path d="M-13 36 Q-16 39 -15 45 Q-15 48 -18 56 Q-12 53 -9 43 Q-6 36 -10 36Z" fill="#8e6b62"/>
 <path d="M6 41 Q1 43 0 50 Q0 54 -2 63 C-4 71 -9 77 -5 82 Q-1 86 4 81 Q9 75 9 65 Q9 58 13 51 Q15 42 10 41Z" fill="#c4977d"/>
 <path d="M7 45 Q4 46 4 52 Q4 62 1 68 Q7 64 9 55 Q12 46 9 45Z" fill="#997a6d"/>
 <path d="M-23 63q3 4 8 2 M-6 78q4 5 10 0" fill="none" stroke="#e1b697" stroke-width="1"/>
 </g>`;
  return group('oak-barre-and-slippers', nodes.join('') + shoes);
}
function wallFinish(wp) {
  const r = rng(641), a = [];
  // Shallow plaster mouldings at the two ends of the room. The central bay
  // remains broad enough for the unified cast to occupy a single surface.
  for (const [x0, x1] of [[-5.28, -2.77], [3.72, 6.15]]) {
    const low = .22, top = 3.75, ins = .027;
    a.push(poly([wp(x0, low), wp(x0, top), wp(x1, top), wp(x1, low)], '#895244', 'opacity=".034"'));
    a.push(
        line(wp(x1, low), wp(x1, top), '#91594e', 1.25),
        line(wp(x1 + ins, low - ins), wp(x1 + ins, top), '#fae2b8', 1.08));
    a.push(
        line(wp(x0, low), wp(x1, low), '#a97660', 1),
        line(wp(x0, low - ins), wp(x1 + ins, low - ins), '#f1cda4', 1.1));
  }
  // Small nicks clustered where shoes and practice equipment brush the wall.
  for (const [cx, cz, n] of [
           [-2.68, .21, 25], [-.94, .11, 17], [2.86, .20, 17], [-3.18, 1.02, 15],
           [1.26, .13, 15]]) {
    for (let i = 0; i < n; i++) {
      const x = cx + (r() - .5) * .47, z = cz + (r() - .5) * .09, sz = .002 + r() ** 3 * .047;
      a.push(poly(
          [
            wp(x, z), wp(x + sz * .46, z + .0035), wp(x + sz, z + .002), wp(x + sz * .62, z - .0015)
          ],
          r() < .45 ? '#966657' : '#f5d4a6', `opacity="${fmt(.3 + r() * .26)}"`));
    }
  }
  return group('the-studio-wall', a.join(''), 'opacity=".55"');
}
function floorFinish(fp) {
  const rand = rng(723), o = [],
        ys = [0, .29, .61, .96, 1.34, 1.75, 2.18, 2.64, 3.15, 3.66, 4.25, 4.85, 5.42, 6.10, 7.0];
  for (let i = 0; i < ys.length - 1; i++) {
    const y = ys[i], next = ys[i + 1], w = next - y;
    if (i % 4 === 0 || i % 5 === 0)
      o.push(poly(
          [fp(-8, y), fp(12, y), fp(12, next), fp(-8, next)], i % 4 === 0 ? '#ffe4ae' : '#85413f',
          `opacity="${i % 4 === 0 ? .065 : .043}"`));
    if (i !== 0)
      o.push(
          line(fp(-9, y), fp(11, y), '#85584e', .65),
          line(fp(-9, y + .014), fp(11, y + .014), '#f5cc9c', .65));
    const start = -8 + rand() * 1.83;
    for (let x = start; x < 10; x += 1.65 + rand() * .85) {
      o.push(line(fp(x, y + .007), fp(x, next - .007), '#966552', .7));
      for (const yy of [y + w * .18, y + w * .84]) {
        const [u, v] = fp(x + .042, yy);
        o.push(`<ellipse cx="${fmt(u)}" cy="${fmt(v)}" rx=".92" ry=".42" fill="#966651"/>`);
      }
    }
    // Long broken grain only along the length of individual planks.
    for (let j = 0; j < 21; j++) {
      let x = -5 + rand() * 12, yy = y + w * (.09 + rand() * .8), l = .12 + rand() ** 2 * 1.16,
          h = w * (.006 + rand() * .017);
      o.push(
          D('M' + pt(fp(x, yy)) + 'Q' + pt(fp(x + l * .55, yy + h)) + ' ' + pt(fp(x + l, yy)) +
                'Q' + pt(fp(x + l * .47, yy - h)) + ' ' + pt(fp(x, yy)) + 'Z',
            rand() < .5 ? '#9f6955' : '#ffe3b2', `opacity="${fmt(.20 + rand() * .25)}"`));
    }
  }
  // Repeated shoe pivots interrupt the grain. Partial arcs have a shared
  // center on the sprung floor and follow its perspective.
  for (const [cx, cy, rr] of [[-1.12, 2.51, .43], [.56, 1.92, .29], [-.10, 3.13, .62]]) {
    for (let j = 0; j < 23; j++) {
      const radius = rr * (.79 + rand() * .3), angle = rand() * Math.PI * 2,
            span = .05 + rand() ** 2 * .7;
      const points = Array.from({length: 8}, (_, k) => {
        const t = angle + span * k / 7;
        return fp(cx + Math.cos(t) * radius, cy + Math.sin(t) * radius);
      });
      o.push(spline(
          points, 'none', false, .9,
          `stroke="${j % 3 === 0 ? '#986a59' : '#ffe3aa'}" stroke-width="${
              fmt(.3 + rand() * .62)}" opacity=".55"`));
    }
  }
  return group('worn-maple-boards', o.join(''));
}
module.exports = {
  paper,
  edging,
  wallFinish,
  floorFinish
};
