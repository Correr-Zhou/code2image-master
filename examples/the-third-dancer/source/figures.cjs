const {pt, D, group} = require('./geometry.cjs');
const plates = require('./contours.cjs'), reference = require('./drawing-anchors.json');
// Inverse-distance weights bind the hand-drawn contours to their projected
// joints. The same interpolation follows the point-light projection on the wall.
function figure(b) {
  const ref = reference[b.name], points = [b.sh, b.head, b.hip, ...b.arms.flat(), ...b.legs.flat()],
        scale = b.s / ref.scale;
  function mapped(x, y) {
    let sx = 0, sy = 0, total = 0;
    for (let i = 0; i < points.length; i++) {
      const dx = x - ref.points[i][0], dy = y - ref.points[i][1],
            w = 1 / (.25 + dx * dx + dy * dy) ** 1.65;
      sx += (points[i][0] + scale * dx) * w;
      sy += (points[i][1] + scale * dy) * w;
      total += w;
    }
    return pt([sx / total, sy / total]);
  }
  const nodes = [];
  for (const [id, contour] of Object.entries(plates[b.name])) {
    const path =
        contour.replace(/(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)/g, (_, x, y) => mapped(+x, +y));
    nodes.push(D(path, b.c, `id="${b.name}-${id}"`));
  }
  return group(b.name, nodes.join('\n'));
}
module.exports = {figure};
