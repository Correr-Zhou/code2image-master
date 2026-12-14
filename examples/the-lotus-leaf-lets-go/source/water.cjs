const S = require('./geometry.cjs'), params = require('./parameters.json'),
      {cam, P, waterBase} = require('./painting.cjs');
const {stroke, bell} = require('./brush.cjs');
const {PI, sin, cos, sqrt, exp, pow} = Math;
const {add, sub, mul, V, dot, unit, fmt, clamp, curve, path, ell, g, line, sampled, gradient, stops} =
    S;
function cloud(id, paint, strength, cx, cy, rx, ry) {
  const defs =
      '<radialGradient id="' + id + '">' + stops([
        [0, paint, strength], [.48, paint, strength * .66], [.82, paint, strength * .17], [1, paint, 0]
      ]) +
      '</radialGradient>';
  return {
    defs, art: ell(cx, cy, rx, ry, 'url(#' + id + ')')
  }
}
function rings(cx, cy, rx, ry, phase, alpha, seed) {
  const rand = S.rng(seed);
  let art = '';
  // Different parts of a very shallow wave pick up different parts of the sky.
  for (let j = 0; j < 3; j++) {
    const a = (1 - j * .245 + rand() * .018), xshift = (rand() - .5) * 2;
    const ps = th =>
        [cx + xshift + a * rx * cos(th) * (1 + .015 * sin(3 * th + .5)),
         cy + a * ry * sin(th) + .72 * sin(2 * th + phase) + .42 * sin(3 * th + j * .18)];
    for (const [begin, end] of [[.04, .84], [1.05, 1.62], [1.77, 2.5], [2.8, 3.68], [4.43, 5.76]]) {
      const b = begin + .09 * rand(), e = end - .12 * rand(),
            pts = sampled(25, t => ps(b + (e - b) * t));
      const w = .36 + .55 * rand();
      art += stroke(pts, t => w * pow(sin(PI * t), .64), '#7e9482', alpha * (.58 + .35 * rand()));
      if (begin < 3)
        art += stroke(
            pts.map(q => [q[0], q[1] + .86]), t => (w + .38) * pow(sin(PI * t), .67), '#fff7dd',
            alpha * (.78 + .3 * rand()))
    }
  }
  return art
}
function water() {
  let defs = '', art = waterBase();
  for (const [id, c, a, x, y, rx, ry] of [
           ['pale-celadon', '#92ada0', .49, 35, 25, 460, 205],
           ['dissolved-umber', '#c2ad7c', .28, 360, 126, 342, 125],
           ['reflected-light', '#fff2d1', .72, 644, 214, 399, 257],
           ['jade-reflection', '#8ca795', .31, 907, 520, 349, 174],
           ['sky-on-water', '#d9dfca', .52, 847, 32, 382, 139],
           ['backwater', '#9ca991', .23, 740, 385, 235, 109]]) {
    const c1 = cloud(id, c, a, x, y, rx, ry);
    defs += c1.defs;
    art += c1.art
  }
  const shadow = sampled(207, s => {
    const q = S.rim(S.N * s);
    return P(sub(q, mul(S.sun, q[2] / S.sun[2])))
  });
  defs +=
      '<filter id="water-shadow-softness" x="-20%" y="-20%" width="150%" height="150%"><feGaussianBlur stdDeviation="5.3"/></filter>';
  art += path(
      curve(shadow.slice(0, -1), true), '#738777', 'none', 1,
      'filter="url(#water-shadow-softness)" opacity=".14"');
  let ripples = rings(170, 115, 82, 13.5, .7, .44, 759) + rings(878, 414, 122, 17, 2, .32, 84921) +
      rings(955, 104, 37, 5.3, 0, .19, 308);
  const rand = S.rng(1812);
  // Broken, low-contrast wind marks drift in loose families across the water.
  for (const [cx, cy, rx, ry] of [
           [151, 115, 129, 22], [887, 414, 143, 28], [735, 519, 171, 14], [31, 35, 128, 13],
           [985, 109, 78, 9]]) {
    for (let j = 0; j < 16; j++) {
      let phi = rand() * PI * 2, d = sqrt(rand()), x = cx + rx * d * cos(phi),
          y = cy + ry * d * sin(phi), len = 3 + pow(rand(), 2) * 28;
      const l = sampled(10, t => [x + len * t, y + .58 * sin(PI * t) + .24 * cos(2 * PI * t + j)]);
      ripples += stroke(l, t => (.26 + .22 * rand()) * sin(PI * t), j % 3 ? '#94a08a' : '#fbefd1', .22)
    }
  }
  return {
    defs, art: g('open-water', art + g('ripple-traces', ripples))
  }
}
function grain() {
  const k = params.grainStrength, rand = S.rng(params.seed + 151);
  const alpha = (v) => fmt(v * k);
  // Fractal fields alter deposit density; independent silk threads remain visible in the reserves.
  function noise(id, frequency, octaves, col, scale, base) {
    const rgb = [1, 3, 5].map(i => parseInt(col.slice(i, i + 2), 16) / 255);
    const values =
        rgb.map(v => '0 0 0 0 ' + fmt(v)).join(' ') + ' ' + fmt(scale) + ' 0 0 0 ' + fmt(base);
    return '<filter id="' + id +
        '" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="' +
        frequency + '" numOctaves="' + octaves + '" seed="' + params.seed % 191 +
        '"/><feColorMatrix type="matrix" values="' + values + '"/></filter>'
  }
  let defs = noise('powdery-silk', '.88 .81', 2, '#463f2c', 2.9, -1.10) +
      noise('green-sediment', '.10 .085', 3, '#c3bb86', 3.8, -1.65) +
      noise('coarse-pigment', '.028 .035', 3, '#22564e', 3.9, -1.85);
  const area = 'M0 0H1000V562.5H0Z';
  let twill = '';
  for (let j = 0; j < 177; j++) {
    const x = j * 1.09 + rand() * .23;
    twill += path(
        'M' + fmt(x) + ' 0q.19 36 -.11 76t.12 71', 'none', j % 5 ? '#f6eed3' : '#655e47',
        .09 + rand() * .13, 'opacity="' + fmt(.12 + .10 * rand()) + '"')
  }
  for (let j = 0; j < 101; j++) {
    const y = j * 1.39 + rand() * .33;
    twill += path(
        'M0 ' + fmt(y) + 'q48 -.3 96 0t97 -.1', 'none', j % 3 ? '#faf1d9' : '#4e5647',
        .12 + rand() * .16, 'opacity="' + fmt(.08 + .12 * rand()) + '"')
  }
  for (let j = 0; j < 227; j++) {
    let x = rand() * 193, y = rand() * 140, dx = rand() > .5 ? (.42 + rand() * 3) : rand() * .38,
        dy = dx > 1 ? rand() * .34 : rand() * 1.7;
    twill += path(
        line([[x, y], [x + dx * .49, y + dy * .59 + .13], [x + dx, y + dy]]), 'none',
        j % 3 ? '#766c50' : '#f5e9bd', rand() * .18 + .09, 'opacity="' + fmt(.12 + rand() * .18) + '"')
  }
  defs += '<pattern id="silk-crossing" patternUnits="userSpaceOnUse" width="193" height="140">' +
      twill + '</pattern>';
  const substrate =
      path(area, '#fff', 'none', 1, 'filter="url(#powdery-silk)" opacity="' + alpha(.60) + '"') +
      path(area, 'url(#silk-crossing)', 'none', 1, 'opacity="' + alpha(3.2) + '"');
  const mineral =
      path(area, '#fff', 'none', 1, 'filter="url(#green-sediment)" opacity="' + alpha(.92) + '"') +
      path(area, '#fff', 'none', 1, 'filter="url(#coarse-pigment)" opacity="' + alpha(1.10) + '"');
  return {
    defs, substrate: g('silk-tooth', substrate),
        mineral: g('mineral-pigment', mineral, 'clip-path="url(#blade-clip)"')
  }
}
module.exports = {
  water,
  grain
};
