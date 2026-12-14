const parameters = require('./parameters.json');
const {ink, paper} = parameters;
const add = (a, b) => a.map((x, i) => x + b[i]), sub = (a, b) => a.map((x, i) => x - b[i]);
const mul = (a, t) => a.map(x => x * t), dot = (a, b) => a.reduce((s, x, i) => s + x * b[i], 0);
const len = a => Math.hypot(...a), unit = a => mul(a, 1 / (len(a) || 1));
const mix = (a, b, t) => add(a, mul(sub(b, a), t));
const norm = a => [-a[1], a[0]], clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const sample = (n, fn) => Array.from({length: n + 1}, (_, i) => fn(i / n));
const f = n => Number(n.toFixed(2)), coords = p => p.map(f).join(' ');
function ik(root, target, L, M, pole) {
  const ray = unit(sub(target, root)),
        dist = clamp(len(sub(target, root)), Math.abs(L - M) + 0.00001, L + M - 0.00001);
  const aim = sub(pole, root), perpendicular = unit(sub(aim, mul(ray, dot(aim, ray))));
  const near = (L * L - M * M + dist * dist) / (2 * dist);
  return [
    root, add(add(root, mul(ray, near)), mul(perpendicular, Math.sqrt(Math.max(0, L * L - near * near)))),
    add(root, mul(ray, dist))
  ];
}
function seed(seed) {
  return () => {
    seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
    return seed / 4294967296;
  };
}
class Plate {
  constructor() {
    this.out = [];
    this.def = [];
  }
  put(s) {
    this.out.push(s);
  }
  path(d, c = ink, attr = '') {
    this.put('<path d="' + d + '" fill="' + c + '" ' + attr + '/>');
  }
  poly(ps, c = ink) {
    this.path('M' + ps.map(coords).join('L') + 'Z', c);
  }
  stroke(ps, w, c = ink) {
    this.path(
        'M' + ps.map(coords).join('L'), 'none',
        'stroke="' + c + '" stroke-width="' + f(w) + '" stroke-linejoin="round" stroke-linecap="round"');
  }
  ellipse(p, rx, ry, c = ink) {
    this.put(
        '<ellipse cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" rx="' + f(rx) + '" ry="' + f(ry) + '" fill="' +
        c + '"/>');
  }
  ribbon(ps, width, c = ink) {
    const n = ps.length;
    const a = [], b = [];
    ps.forEach((p, i) => {
      const v = norm(unit(sub(ps[Math.min(n - 1, i + 1)], ps[Math.max(0, i - 1)])));
      const w = typeof width === 'function' ? width(i / (n - 1)) : width;
      a.push(add(p, mul(v, w / 2)));
      b.push(add(p, mul(v, -w / 2)));
    });
    this.poly(a.concat(b.reverse()), c);
  }
  cut(ps, w, c = paper, pow = .76) {
    this.ribbon(ps, t => w * Math.pow(Math.max(0, Math.sin(Math.PI * t)), pow), c);
  }
  group(id) {
    this.put('<g id="' + id + '">');
  }
  end() {
    this.put('</g>');
  }
  doc() {
    return '<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 1280 720"><title>' +
        parameters.title.replaceAll('&', '&amp;').replaceAll('<', '&lt;') +
        '</title><desc>Original single-ink woodcut of two fishers lowering a wind-filled sail at a timber wharf.</desc><defs>' +
        this.def.join('') + '</defs><rect width="1280" height="720" fill="' + paper + '"/>' +
        this.out.join('\n') + '</svg>';
  }
}
module.exports = {
  ink,
  paper,
  add,
  sub,
  mul,
  dot,
  len,
  unit,
  mix,
  norm,
  clamp,
  sample,
  f,
  coords,
  ik,
  seed,
  Plate
};
