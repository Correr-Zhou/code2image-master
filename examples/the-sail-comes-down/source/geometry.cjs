const {add, mix, ik} = require('./native.cjs');
const rad = Math.PI / 180;
function project(cam) {
  let a = cam.az * rad, e = cam.el * rad;
  return ([x, y, z]) =>
             [cam.ox + cam.s * (x * Math.cos(a) + y * Math.sin(a)),
              cam.oy - cam.s * (z * Math.cos(e) + (y * Math.cos(a) - x * Math.sin(a)) * Math.sin(e))];
}
// Patch between yard and lowered foot. Cross-wind load bows a tensioned strip; its belly vanishes at the
// held corners.
function cloth(u, v, pressure = 1) {
  const head = mix([-1.39, .09, 3.41], [1.52, .12, 4.09], u);
  const foot = mix([-1.20, -.07, 2.07], [1.75, -.24, 1.94], u);
  const q = mix(head, foot, v), spring = 4 * v * (1 - v);
  const draw = Math.sin(Math.PI * u), load = pressure * spring;
  q[0] += load * (.11 + .58 * u);
  q[1] -= load * (.52 + .50 * draw);
  q[2] += load * (.18 + .18 * u) + .085 * draw * (1 - v) - .34 * draw * v;
  q[0] += .115 * Math.sin(5.5 * Math.PI * v) * v * v * (.2 + .8 * u);
  q[2] += .09 * Math.sin(3 * Math.PI * u + .6) * v ** 3;
  return q;
}
const boomAt = x => [x, -.09, 2.10 - .185 * (x + 1.55)];
function crew(pressure = 1) {
  return [
    makePerson(
        -2.35, -.23, 1.48, -2.23, 1.96, 1, [[-2.02, -.12, .76], [-2.75, -.34, .76]],
        [boomAt(-1.61), boomAt(-1.83)]),
    makePerson(
        2.46, -.27, 1.47, 2.29, 1.99, -1, [[2.08, -.17, .74], [2.86, -.40, .74]],
        [cloth(.96, .91, pressure), cloth(1, 1, pressure)])
  ];
}
function makePerson(x, y, z, sx, sz, face, feet, hands) {
  const hip = [x, y, z], shoulder = [sx, y, sz], legs = [], arms = [];
  for (let i = 0; i < 2; i++) {
    let side = (i ? -.11 : .11);
    let r = add(hip, [side * face, side, 0]), t = add(feet[i], [0, 0, .06]);
    legs.push(ik(r, t, .45, .435, add(r, [.8 * face, -.05, -.37])));
    r = add(shoulder, [side * face * .55, side, -.015 * i]);
    arms.push(ik(r, hands[i], .342, .345, add(r, [-face * .04, -.06, -.65])));
  }
  return {hip, shoulder, head: add(shoulder, [face * .06, 0, .174]), face, legs, arms, feet, hands};
}
function boat(t, side, zside = 'rail') {
  const x = -4.05 + t * 7.52;
  const beam = .92 * Math.pow(Math.sin(Math.PI * t * .91), .70) * Math.pow(t + .03, .12);
  const rise = .76 + .52 * Math.pow(1 - t, 3) + .17 * t ** 4;
  if (zside === 'bottom')
    return [
      x + .46 * (1 - t) ** 5 - .24 * t ** 5, beam * side * .70, -.025 + .32 * (1 - t) ** 4 + .20 * t ** 4
    ];
  return [x, beam * side, rise];
}
const mastFoot = [-1.22, .10, .67], mastTop = [-1.07, .10, 4.65];
module.exports = {
  project,
  cloth,
  crew,
  boat,
  boomAt,
  mastFoot,
  mastTop
};
