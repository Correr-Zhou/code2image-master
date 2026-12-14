// Cubic carving centerlines with a changing cross section. Fillets and cut-in
// grooves follow the tangent of each lock; all of the ribbons are editable.
const {
  P,
  S,
  G,
  lin,
  use,
  n,
  pi,
  sin,
  cos,
  mix,
  pathPts,
} = require("./paint.cjs");
function spline(v, t) {
  let count = (v.length - 2) / 6,
    i = Math.min(count - 1, Math.floor(t * count)),
    k = i * 6,
    u = t * count - i,
    s = 1 - u;
  let p = [0, 1].map(
    (j) =>
      s * s * s * v[k + j] +
      3 * s * s * u * v[k + 2 + j] +
      3 * s * u * u * v[k + 4 + j] +
      u * u * u * v[k + 6 + j],
  );
  let d = [0, 1].map(
    (j) =>
      3 * s * s * (v[k + 2 + j] - v[k + j]) +
      6 * s * u * (v[k + 4 + j] - v[k + 2 + j]) +
      3 * u * u * (v[k + 6 + j] - v[k + 4 + j]),
  );
  let l = Math.hypot(...d) || 1;
  return [p[0], p[1], -d[1] / l, d[0] / l];
}
const tuft = (v, w, bias = 0.45, tip = 0) =>
  Array.from({ length: 43 }, (_, i) => {
    let t = i / 42,
      [x, y, nx, ny] = spline(v, t);
    let a = Math.pow(
      Math.max(0, sin(pi * t ** (Math.log(0.5) / Math.log(bias)))),
      0.63,
    );
    return {
      x,
      y,
      nx,
      ny,
      w: w * (0.025 + 0.975 * a) * (1 - 0.18 * t) + tip * t,
    };
  });
function strip(r, u, v) {
  let left = [],
    right = [];
  for (let i = 0; i < r.length; i++) {
    let { x, y, nx, ny, w } = r[i],
      a = typeof u === "function" ? u(i / (r.length - 1)) : u,
      b = typeof v === "function" ? v(i / (r.length - 1)) : v;
    left.push([x + nx * w * a, y + ny * w * a]);
    right.push([x + nx * w * b, y + ny * w * b]);
  }
  return pathPts([...left, ...right.reverse()], true);
}
function taper(v, w, c, bias = 0.44) {
  return P(strip(tuft(v, w, bias), -1, 1), c);
}
function toneAt(cols, t) {
  t = Math.max(0, Math.min(0.999, t));
  let i = 0;
  while (i + 1 < cols.length && t > cols[i + 1][0]) i++;
  let [a, c] = cols[i],
    [b, d] = cols[i + 1];
  return mix(c, d, (t - a) / (b - a));
}
function carved(pt, v, w, variant = 0, pale = 1) {
  let r = tuft(v, w, 0.44 + 0.055 * sin(variant * 2)),
    body = P(strip(r, -1, 1), "#874f53");
  let col = [
    [0, "#835154"],
    [0.11, "#ba7f68"],
    [0.23, "#e8b78e"],
    [0.34, "#ffdbac"],
    [0.46, "#e9ae84"],
    [0.68, "#c8846e"],
    [0.82, "#ad695e"],
    [0.96, "#884e51"],
    [1, "#744651"],
  ];
  const groups = 34;
  for (let i = 0; i < groups; i++) {
    const u = i / groups,
      color = toneAt(col, u + 0.013);
    let fill = mix("#70424c", color, pale);
    body += P(
      strip(r, u * 2 - 1, Math.min(1, ((i + 1.45) / groups) * 2 - 1)),
      fill,
    );
  }
  for (let a of [-0.64, 0.39, 0.61]) {
    let left = (t) => a + 0.09 * sin(t * pi * 2 + variant),
      right = (t) => left(t) + 0.017 * Math.sin(pi * t) ** 0.5;
    body += P(
      strip(r, left, right),
      a < 0 ? "#ffe0b0" : "#965d58",
      'opacity=".67"',
    );
  }
  return body;
}
const crest =
  "M 300 152 Q 298 137 315 127 C 331 115 348 120 362 128 C 374 137 390 142 402 134 Q 401 145 391 149 Q 409 163 425 147 Q 426 164 412 172 Q 429 187 446 169 Q 449 187 433 198 Q 449 211 464 197 Q 469 215 452 224 Q 470 238 484 222 Q 489 240 471 251 Q 452 263 428 248 Q 414 250 397 238 Q 379 227 374 206 Q 370 183 351 169 Q 332 149 311 160Z";
const tailShape =
  "M 653 243 C 676 215 699 215 721 232 C 750 255 763 285 793 271 Q 807 266 811 251 Q 815 274 795 287 Q 818 286 833 264 Q 828 308 794 320 Q 804 326 821 315 Q 809 338 786 339 Q 769 340 754 332 Q 757 350 777 357 Q 740 357 721 328 C 706 301 707 269 684 261 Q 674 258 666 272Z";
function mane(pt) {
  let b = P(crest, use("hair"));
  const locks = [
    [
      [308, 148, 331, 99, 364, 146, 384, 143, 392, 144, 397, 139, 401, 134],
      10.2,
      0.94,
    ],
    [
      [321, 140, 352, 110, 365, 158, 394, 156, 408, 157, 418, 152, 425, 147],
      12,
      0.99,
    ],
    [
      [326, 144, 355, 134, 365, 167, 394, 163, 416, 160, 417, 169, 409, 175],
      9.6,
      0.89,
    ],
    [
      [339, 146, 365, 133, 379, 184, 405, 180, 427, 180, 439, 182, 446, 169],
      13,
      0.98,
    ],
    [
      [338, 151, 377, 145, 359, 199, 397, 201, 410, 202, 424, 198, 428, 187],
      11.5,
      0.98,
    ],
    [
      [355, 156, 378, 147, 378, 215, 419, 207, 443, 205, 451, 212, 464, 197],
      13.6,
      0.85,
    ],
    [
      [348, 157, 376, 171, 355, 207, 389, 225, 402, 231, 417, 224, 416, 215],
      9.6,
      0.95,
    ],
    [
      [371, 175, 398, 178, 380, 229, 421, 228, 439, 227, 446, 224, 452, 214],
      13.7,
      0.81,
    ],
    [
      [386, 196, 408, 196, 394, 246, 436, 240, 457, 236, 474, 243, 484, 222],
      12.2,
      0.86,
    ],
    [
      [382, 192, 401, 229, 390, 247, 421, 253, 437, 257, 448, 254, 454, 248],
      7.3,
      0.74,
    ],
    [
      [317, 140, 296, 136, 304, 160, 282, 167, 275, 170, 272, 174, 271, 179],
      7.5,
      0.98,
    ],
    [
      [320, 143, 308, 146, 310, 160, 290, 164, 279, 166, 277, 170, 274, 171],
      4.8,
      0.93,
    ],
  ];
  locks.forEach(([v, w, a], i) => (b += carved(pt, v, w, i, a)));
  return b;
}
function tail(pt) {
  let b = P(tailShape, use("hair"));
  const locks = [
    [
      [
        659, 248, 684, 212, 706, 217, 730, 240, 749, 260, 779, 297, 804, 266,
        810, 260, 810, 255, 811, 251,
      ],
      12,
      0.79,
    ],
    [
      [664, 243, 699, 209, 723, 249, 744, 267, 774, 294, 788, 294, 816, 279],
      12,
      0.91,
    ],
    [
      [663, 250, 693, 218, 719, 258, 740, 282, 774, 323, 812, 304, 833, 264],
      13,
      0.9,
    ],
    [
      [671, 247, 706, 226, 722, 288, 748, 303, 768, 318, 788, 325, 802, 307],
      12,
      0.81,
    ],
    [
      [672, 249, 706, 240, 707, 287, 734, 313, 761, 339, 798, 346, 821, 315],
      11.5,
      0.79,
    ],
    [
      [676, 253, 705, 246, 702, 286, 723, 318, 733, 337, 750, 347, 762, 346],
      9.8,
      0.72,
    ],
    [
      [676, 251, 711, 243, 700, 311, 734, 339, 745, 350, 762, 357, 777, 357],
      8.6,
      0.72,
    ],
    [
      [680, 246, 707, 240, 714, 292, 744, 309, 758, 317, 768, 323, 766, 333],
      5.3,
      0.84,
    ],
  ];
  locks.forEach(([v, w, a], i) => (b += carved(pt, v, w, i + 8, a)));
  return (
    b +
    pt.clip(
      tailShape,
      pt.wash(780, 333, 114, 73, "#3a354d", 0.69, -15) +
        pt.wash(720, 253, 49, 39, "#a78281", 0.29, 25) +
        pt.band("M 723 286 C 749 329 786 342 811 319", "#5e5368", 4, 3, 0.26),
    )
  );
}
module.exports = { spline, tuft, strip, taper, carved, mane, tail, toneAt };
