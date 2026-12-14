const pi = Math.PI,
  sin = Math.sin,
  cos = Math.cos,
  n = (v) => Number(v.toFixed(3));
const P = (d, c, extra = "") => `<path d="${d}" fill="${c}" ${extra}/>`;
const S = (d, c, w, o = 1) =>
  P(
    d,
    "none",
    `stroke="${c}" stroke-width="${w}" opacity="${o}" stroke-linecap="round" stroke-linejoin="round"`,
  );
const E = (x, y, rx, ry, c, extra = "") =>
  `<ellipse cx="${n(x)}" cy="${n(y)}" rx="${n(rx)}" ry="${n(ry)}" fill="${c}" ${extra}/>`;
const R = (x, y, w, h, c) =>
  `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}"/>`;
const G = (s, t = "", extra = "") => `<g transform="${t}" ${extra}>${s}</g>`;
const use = (id) => `url(#${id})`;
const stops = (a) =>
  a
    .map(
      ([p, c, o = 1]) =>
        `<stop offset="${p}" stop-color="${c}" stop-opacity="${o}"/>`,
    )
    .join("");
const lin = (id, a, x = 0, y = 0, x2 = 0, y2 = 1) =>
  `<linearGradient id="${id}" x1="${x * 100}%" y1="${y * 100}%" x2="${x2 * 100}%" y2="${y2 * 100}%">${stops(a)}</linearGradient>`;
const rad = (id, a, cx = 0.5, cy = 0.5, rx = 0.5) =>
  `<radialGradient id="${id}" cx="${cx}" cy="${cy}" r="${rx}">${stops(a)}</radialGradient>`;
const glow = (id, c) =>
  rad(id, [
    [0, c, 0.87],
    [0.23, c, 0.49],
    [0.65, c, 0.11],
    [1, c, 0],
  ]);
const baseDefs = () =>
  lin(
    "pole",
    [
      [0, "#393342"],
      [0.15, "#8e6954"],
      [0.32, "#c8a06d"],
      [0.42, "#f2d3a1"],
      [0.55, "#ac7950"],
      [0.76, "#6b4a46"],
      [1, "#352b36"],
    ],
    0,
    0,
    1,
    0,
  ) +
  lin(
    "far",
    [
      [0, "#a997a3"],
      [0.55, "#a192a9"],
      [0.75, "#685d74"],
      [1, "#867580"],
    ],
    0,
    0,
    0.9,
    0.3,
  ) +
  lin(
    "hair",
    [
      [0, "#f2c195"],
      [0.19, "#d79573"],
      [0.5, "#b46e61"],
      [0.7, "#885054"],
      [1, "#553b4c"],
    ],
    0.3,
    0,
    0.62,
    1,
  ) +
  lin(
    "gold",
    [
      [0, "#fff0be"],
      [0.22, "#efc387"],
      [0.46, "#ad7954"],
      [0.67, "#d59b69"],
      [1, "#765046"],
    ],
    0.2,
    0,
    0.6,
    1,
  );
function space(cam) {
  const a = (cam.yaw * pi) / 180,
    b = (cam.tilt * pi) / 180,
    k = cam.zoom;
  const project = (x, y, z) => [
    500 + k * ((x - cam.cx) * cos(a) - z * sin(a)),
    281.25 +
      k *
        ((y - cam.cy) * cos(b) + sin(b) * ((x - cam.cx) * sin(a) + z * cos(a))),
  ];
  const mat = (z) => {
    let [x, y] = project(0, 0, z);
    return `matrix(${[k * cos(a), k * sin(b) * sin(a), 0, k * cos(b), x, y].map(n).join(" ")})`;
  };
  return { project, mat, eye: [sin(a) * cos(b), -sin(b), cos(a) * cos(b)] };
}
const pathPts = (points, close = false) =>
  "M " +
  points.map((p) => p.map(n).join(" ")).join(" L ") +
  (close ? " Z" : "");
function ring(t, y, r = 785) {
  return [475 + r * sin(t), y, -672 + r * cos(t)];
}
const angles = (a, b, count) =>
  Array.from({ length: count + 1 }, (_, i) => a + ((b - a) * i) / count);
function lights(count = 4) {
  return angles(-1.04, 1.04, 24).map((t, i) => ({
    p: ring(t, 99, 790),
    on: i >= 7 && i < 7 + count,
    t,
  }));
}
const norm = (v) => {
  let l = Math.hypot(...v);
  return v.map((q) => q / l);
};
function gleams(sc, ls, ell) {
  let [x, y, z, rx, ry, rz] = ell,
    bits = "";
  for (const l of ls.filter((l) => l.on)) {
    let light = norm(l.p.map((q, i) => q - [x, y, z][i])),
      half = norm(light.map((q, i) => q + sc.eye[i]));
    let rr = [rx, ry, rz],
      den = Math.hypot(...half.map((q, i) => q * rr[i]));
    let g = half.map((q, i) => (q * rr[i] ** 2) / den);
    bits += E(x + g[0], y + g[1], 1.75, 0.95, "#fff1cb", 'opacity=".83"');
  }
  return bits;
}
function svg(bits, extra = "", title = "", pageWidth = 2560) {
  const titleText = title
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;");
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${pageWidth}" height="${pageWidth * 9 / 16}" viewBox="0 0 1000 562.5"><title>${titleText}</title><defs>${baseDefs()}${extra}</defs>${bits}</svg>`;
}

const rgb = (s) => s.match(/[a-f0-9]{2}/gi).map((k) => parseInt(k, 16));
const mix = (a, b, t) =>
  "#" +
  rgb(a)
    .map((v, i) =>
      Math.round(v * (1 - t) + rgb(b)[i] * t)
        .toString(16)
        .padStart(2, "0"),
    )
    .join("");
class Paint {
  constructor() {
    this.defs = "";
    this.seq = 0;
  }
  id(pre) {
    return pre + this.seq++;
  }
  clip(path, paint) {
    let id = this.id("mask");
    this.defs += `<clipPath id="${id}">${P(path, "white")}</clipPath>`;
    return `<g clip-path="url(#${id})">${paint}</g>`;
  }
  wash(x, y, rx, ry, c, alpha = 1, angle = 0) {
    let id = "spray" + c.slice(1);
    if (!this.defs.includes('id="' + id + '"'))
      this.defs += rad(id, [
        [0, c, 1],
        [0.22, c, 0.83],
        [0.48, c, 0.49],
        [0.72, c, 0.2],
        [0.9, c, 0.045],
        [1, c, 0],
      ]);
    return G(
      E(0, 0, rx, ry, use(id)),
      `translate(${x} ${y}) rotate(${angle})`,
      `opacity="${alpha}"`,
    );
  }
  blur(bits, r) {
    let id = "soft" + String(r).replace(".", "p");
    if (!this.defs.includes('id="' + id + '"'))
      this.defs += `<filter id="${id}" x="-100%" y="-100%" width="300%" height="300%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="${r}"/></filter>`;
    return `<g filter="url(#${id})">${bits}</g>`;
  }
  band(d, c, w, soft = 0, o = 1) {
    let s = S(d, c, w, o);
    return soft ? this.blur(s, soft) : s;
  }
}
function random(seed) {
  let state = seed >>> 0;
  return () => {
    state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
    return state / 4294967296;
  };
}
module.exports = {
  P,
  S,
  E,
  R,
  G,
  use,
  lin,
  rad,
  glow,
  baseDefs,
  space,
  pathPts,
  ring,
  angles,
  lights,
  gleams,
  norm,
  svg,
  n,
  pi,
  sin,
  cos,
  Paint,
  rgb,
  mix,
  random,
  stops,
};
