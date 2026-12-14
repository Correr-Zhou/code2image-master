const S = require('./geometry.cjs'), params = require('./parameters.json');
const {path, curve, gradient, sampled} = S;
const cam = S.camera(params.camera), P = cam.project, F = (t, r) => P(S.leaf(t, r)),
      K = (t, r) => P(S.folded(t, r));
const pigment = params.pigments;
const rimPts = sampled(S.N * 16, s => P(S.rim(s * S.N))).slice(0, -1), blade = curve(rimPts, true);
const turnLo = -2.55, turnHi = 5.75;
const foldPath = curve(
    [
      ...sampled(120, s => K(S.mix(turnLo, turnHi, s), 0)),
      ...sampled(120, s => K(S.mix(turnHi, turnLo, s), 1))
    ],
    true);
const defsBase = '<clipPath id="blade-clip"><path d="' + blade +
    '"/></clipPath><clipPath id="turn-clip"><path d="' + foldPath + '"/></clipPath>';
function lowerCoat() {
  const edge = curve(
      [...sampled(108, s => P(S.rim(s * 13))), ...sampled(108, s => P(S.roll((1 - s) * 13)))], true);
  return path(edge, '#919a72', pigment.ink, .9)
}
function waterBase() {
  return path('M0 0H1000V562.5H0Z', 'url(#water-base)')
}
const waterDef = gradient(
    'water-base', [30, 18], [938, 572],
    [[0, '#c2c6ad'], [.39, pigment.water], [.75, '#eae4cb'], [1, '#cbd0b7']]);
module.exports = {
  cam,
  P,
  F,
  K,
  blade,
  foldPath,
  rimPts,
  defsBase,
  waterDef,
  lowerCoat,
  waterBase
};
