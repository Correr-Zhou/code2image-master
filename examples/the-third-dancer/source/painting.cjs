const surf = require('./surfaces.cjs');
const g = require('./geometry.cjs'), {add, lerp, pt, D, poly, group, castWorld, posed} = g;
const {figure} = require('./figures.cjs'), P = require('./parameters.json'), C = P.palette;
const cam = g.makeCam(P.camera), project = cam.project, s = cam.scale,
      wp = (x, z) => project([x, 0, z]), fp = (x, y) => project([x, y, 0]);
const B = g.scene();
const casts = p => project(castWorld(p));
function wallActor() {
  const [a, b] = B, sz = s * P.light[1] / (P.light[1] - a.hip[1]), q = posed(a, casts, sz);
  q.c = C.shadow;
  q.name = 'joined-shadow';
  q.arms = [a.arms[0].map(casts), b.arms[0].map(casts)];
  q.arms[1][0] = add(q.sh, [sz * .091, sz * .017]);
  q.legs = [b.legs[0].map(casts), a.legs[1].map(casts)];
  q.legs[0][0] = add(q.hip, [sz * .038, 0]);
  return q;
}
function cut(id, shape) { return `<clipPath id="${id}">${shape}</clipPath>`; }
function clipped(id, nodes, mask) { return group(id, nodes, `clip-path="url(#${mask})"`); }
const wallShape = poly([wp(-50, 0), wp(50, 0), wp(50, 35), wp(-50, 35)], '#fff');
const floorShape = poly([fp(-50, 0), fp(50, 0), fp(50, 35), fp(-50, 35)], '#fff');
function lightContour(size = 1) {
  const pts = [], ground = [], L = P.light;
  for (let i = 0; i <= 360; i++) {
    const a = i * Math.PI / 180, x = .75 + size * (4.1 * Math.cos(a) + 1.2 * Math.sin(a)),
          z = 1.12 + size * 2.34 * Math.sin(a);
    pts.push(wp(x, z));
    if (z <= 0) {
      const t = L[2] / (L[2] - z);
      ground.push(fp(L[0] + t * (x - L[0]), L[1] * (1 - t)));
    }
  }
  return {pts, ground};
}
const cone = lightContour(1), rim = lightContour(1.019);
function shadowPaths() {
  const a = B[0], h = castWorld([a.legs[1][2][0], a.legs[1][2][1], 0]);
  const shoeJoin = wp(h[0], 0), o = [];
  for (const [i, b] of B.entries()) {
    const ankle = project(b.legs[1][2]),
          toe = i ? add(ankle, [-.132 * s, .069 * s]) : add(ankle, [.115 * s, .068 * s]);
    const heel = i ? add(ankle, [.025 * s, .057 * s]) : add(ankle, [-.021 * s, .041 * s]);
    const toeWall = add(shoeJoin, i ? [-20, -2.6] : [11, 1.4]),
          heelWall = add(shoeJoin, i ? [4, .52] : [-11, -1.5]);
    const side = lerp(toe, toeWall, .30), ridge = lerp(heel, heelWall, .52);
    o.push(
        D('M' + pt(heel) + 'Q' + pt(lerp(heel, toe, .5)) + ' ' + pt(toe) + 'Q' +
              pt(add(side, [2, i ? 5.7 : 2.0])) + ' ' + pt(toeWall) + 'L' + pt(heelWall) + 'Q' +
              pt(add(ridge, [-1, i ? -4.8 : -1.2])) + ' ' + pt(heel) + 'Z',
          C.floorShadow));
  }
  return clipped('shadows-on-the-floor', o.join(''), 'floor');
}
function roomBase() {
  let w = '<rect width="1200" height="675" fill="url(#outside)"/>';
  w += clipped('warm-edge', poly(rim.pts, '#df9571') + poly(cone.pts, 'url(#pool)'), 'wall');
  return w;
}
function skirting() {
  const o = [];
  for (const [lo, hi, cl] of [
           [0, .032, '#c88d6e'], [.032, .064, '#e8b784'], [.064, .072, '#c29271']])
    o.push(poly([wp(-30, lo), wp(30, lo), wp(30, hi), wp(-30, hi)], cl));
  return group('skirting', o.join(''));
}
function flooring() {
  let o = poly([fp(-50, 0), fp(50, 0), fp(50, 25), fp(-50, 25)], 'url(#boards)');
  o += poly(rim.ground, '#cd9069') + poly(cone.ground, 'url(#floorpool)');
  return clipped('sprung-floor', o, 'floor');
}
function defs() {
  return '<defs>' + surf.paper(P.seed, P.grain) + cut('wall', wallShape) +
      cut('floor', floorShape) +
      `
 <linearGradient id="outside" x1=".12" y1="0" x2=".89" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="${
             C.plaster}"/><stop offset="1" stop-color="#bf7863"/></linearGradient>
 <radialGradient id="pool" cx=".36" cy=".65" r=".74"><stop stop-color="${
             C.paper}"/><stop offset=".64" stop-color="#f8d3a0"/><stop offset="1" stop-color="${
             C.poolBase}"/></radialGradient>
 <linearGradient id="boards" x1="0" y1="0" x2="0" y2="1"><stop stop-color="${
             C.floor}"/><stop offset="1" stop-color="#995f58"/></linearGradient>
 <linearGradient id="floorpool" x1="0" y1="0" x2=".15" y2="1"><stop stop-color="#ebb785"/><stop offset=".80" stop-color="${
             C.floorLight}"/><stop offset="1" stop-color="#d8a17a"/></linearGradient>
 </defs>`;
}
function compose() {
  const tooth = '<rect width="1200" height="675" fill="url(#tooth)"/>';
  const parts = [
    defs(), roomBase(), clipped('plaster-panels', surf.wallFinish(wp), 'wall'), tooth, skirting(),
    clipped('on-the-rehearsal-wall', figure(wallActor()), 'wall'), flooring(), surf.floorFinish(fp),
    clipped('board-surface', tooth, 'floor'), shadowPaths(), surf.edging(wp, project)
  ];
  const backToFront = [...B].sort((a, b) => cam.depth(a.hip) - cam.depth(b.hip));
  for (const dancer of backToFront) parts.push(figure(posed(dancer, project, s)));
  return g.svg(parts.join(''));
}
module.exports = {compose};
