// A varying-width stroke is stored as an editable closed path with two edges.
const {curve, unit, sub, add, mul, clamp, path} = require('./geometry.cjs');
function stroke(points, width, fill, opacity = 1) {
  const left = [], right = [];
  points.forEach((p, i) => {
    const t = i / (points.length - 1);
    const d = unit(
        sub(points[Math.min(i + 1, points.length - 1)].slice(0, 2),
            points[Math.max(i - 1, 0)].slice(0, 2)));
    const w = (typeof width === 'function' ? width(t) : width) * .5;
    const step = [-d[1] * w, d[0] * w];
    left.push(add(p.slice(0, 2), step));
    right.push(sub(p.slice(0, 2), step))
  });
  const l = curve(left), r = curve(right.reverse());
  return path(l + ' L' + r.slice(1) + ' Z', fill, 'none', 1, 'opacity="' + opacity + '"')
}
const bell = (x, c, w) => Math.exp(-Math.pow((x - c) / w, 2)), smooth = t => {
  t = clamp(t);
  return t * t * (3 - 2 * t)
};
module.exports = {
  stroke,
  bell,
  smooth
};
