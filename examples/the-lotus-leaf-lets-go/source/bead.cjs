const S = require('./geometry.cjs'), {cam, P, F} = require('./painting.cjs'),
      {stroke} = require('./brush.cjs');
const {
  PI,
  cos,
  sin,
  sqrt,
  max
} = Math,
    {mul, add, sub, dot, unit, V, clamp, fmt, curve, path, ell, g, stops, gradient, sampled} = S;
function refract(incident, n, eta) {
  const c = -dot(n, incident), k = 1 - eta * eta * (1 - c * c);
  return k >= 0 ? add(mul(incident, eta), mul(n, eta * c - sqrt(k))) : incident
}
function bead() {
  const {cp, fp, centre, foot, r} = S.beadFrame(cam), R = S.beadRadius;
  // At this elevation the cap silhouette is nearly circular. The bottom flattens over the contact arc.
  const origin = [cp[0] - .15, cp[1] - .73], to = (a, b) => [origin[0] + a * r, origin[1] + b * r],
        rounded = (u, v) => to(u * (1 + .048 * v), v * (v > 0 ? .83 : 1.0));
  const outline = curve(sampled(72, t => rounded(cos(2 * PI * t), sin(2 * PI * t))).slice(0, -1), true);
  let defs = '<clipPath id="meniscus"><path d="' + outline + '"/></clipPath>';
  defs += gradient(
      'liquid-sky', to(-.48, -.88), to(.65, .51),
      [[0, '#b9c6a8'], [.22, '#e5e6cf'], [.49, '#d7e0c9'], [.76, '#c5d5bb'], [1, '#94af95']]);
  defs += gradient(
      'bent-leaf', to(-.15, -.55), to(.1, .94),
      [[0, '#5e836f'], [.33, '#a3b59a'], [.63, '#779b85'], [.82, '#4e7665'], [1, '#c4d2ad']]);
  // Send rays through the curved air-water surface and back to the local plane.
  // The displaced silhouette of the blade under the lens supplies the internal color break.
  const localRim = sampled(140, t => S.rim(32.9 + t * 4.4));
  // The very tip doubles back underneath the cap. Keep the turning silhouette in the refracted view.
  const inside = (q) => {
    let w = false;
    for (let i = 0, j = localRim.length - 1; i < localRim.length; j = i++) {
      const a = localRim[i], b = localRim[j];
      if ((a[1] > q[1]) !== (b[1] > q[1]) &&
          q[0] < (b[0] - a[0]) * (q[1] - a[1]) / (b[1] - a[1]) + a[0])
        w = !w
    }
    return w
  };
  const boundaryPoint = (u, v) => {
    const zz = sqrt(max(0, 1 - u * u - v * v)),
          n = add(add(mul(cam.right, u), mul(cam.up, -v)), mul(cam.toward, zz));
    const pos = add(centre, mul(n, R)), ray = refract(mul(cam.toward, -1), n, 1 / 1.333);
    const innerLength = -2 * R * dot(n, ray), rear = add(pos, mul(ray, innerLength));
    const touching = rear[2] < foot[2],
          ref = touching ? ray : refract(ray, mul(unit(sub(rear, centre)), -1), 1.333);
    const start = touching ? pos : rear, dist = (foot[2] - start[2]) / ref[2],
          hit = add(start, mul(ref, dist));
    // Model the contact-side optical flattening and the displaced image of the returning rim.
    const bow = R * (.39 * u * u - .16 * u - .09);
    hit[1] += bow;
    hit[0] += .12 * R * v;
    return inside(hit) ? -1 : 1
  };
  let lens = '';
  for (let i = 0; i < 118; i++) {
    const v = -1 + (i + .5) * 2 / 118, bound = sqrt(max(0, 1 - v * v)), n = 116;
    let a = null;
    for (let j = 0; j <= n; j++) {
      const u = -bound + 2 * bound * j / n, on = j < n && boundaryPoint(u, v) < 0;
      if (on && a === null)
        a = u;
      else if (!on && a !== null) {
        const q = rounded(a, v), b = rounded(u + .006, v);
        lens += path('M' + S.xy(q) + 'H' + fmt(b[0]), 'none', 'url(#bent-leaf)', r * 2.22 / 118);
        a = null
      }
    }
  }
  const incident = mul(S.sun, -1),
        hit = add(centre, mul(incident, (foot[2] - centre[2]) / incident[2])), shade = P(hit);
  let art = ell(shade[0] + 1, shade[1] + 2.7, r * .83, r * .25, '#576c52',
                'opacity=".57" clip-path="url(#blade-clip)"') +
      ell(fp[0] + .6, fp[1] + 3.1, r * .61, r * .13, '#3f614f', 'opacity=".83"');
  art += path(outline, 'url(#liquid-sky)', '#69866f', .66) +
      g('refracted-margin', lens, 'clip-path="url(#meniscus)"');
  const arc = (start, end, scale, width, c, opacity = 1) =>
      stroke(sampled(24, t => {
               let a = start + (end - start) * t;
               return rounded(cos(a) * scale, sin(a) * scale)
             }), t => width * (.16 + .84 * powSin(t)), c, opacity);
  art += arc(.03, 2.38, .93, .75, '#355f50', .70) + arc(.62, 1.48, .82, .95, '#e8efce', .90);
  art += arc(-2.95, -1.18, .908, .65, '#fff8db', .83) + arc(-.34, .55, .967, .61, '#d4e1c3', .97);
  const shine = [[-.72, -.46], [-.51, -.70], [-.22, -.74], [-.32, -.65], [-.58, -.47]];
  art += path(curve(shine.map(q => to(...q)), true), '#fffbe6') +
      ell(...to(-.63, -.29), r * .07, r * .061, '#fff9de');
  art += path(curve([[.54, .47], [.61, .38], [.64, .29]].map(q => to(...q))), 'none', '#e5e8cd', .43);
  return {
    defs, art: g('rain-bead', art)
  }
}
const powSin = t => Math.pow(Math.sin(PI * t), .71);
module.exports = {bead};
