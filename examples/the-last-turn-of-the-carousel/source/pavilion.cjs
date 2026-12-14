// The deck, bead-and-reel cornice, bulbs and posts share the circular plan.
// Project the carved boards first, then stamp relief in their local tangent planes.
const {
  P,
  S,
  E,
  R,
  G,
  use,
  lin,
  rad,
  glow,
  space,
  pathPts,
  ring,
  angles,
  lights,
  n,
  pi,
  sin,
  cos,
  mix,
  random,
} = require("./paint.cjs");
const { scallop, fillet, stud } = require("./tack.cjs");
function pavilion(cam, ls, pt, params) {
  const sc = space(cam),
    proj = (p) => sc.project(...p),
    rng = random(params.seed + 3);
  const fill = (ps, c) => P(pathPts(ps.map(proj), true), c);
  const line = (ps, c, w, o = 1) => S(pathPts(ps.map(proj)), c, w, o);
  const arc = (y, r = 785, start = -1.1, end = 1.65) =>
    angles(start, end, 135).map((t) => ring(t, y + 27, r));
  pt.defs +=
    lin(
      "evening",
      [
        [0, "#161c29"],
        [0.25, "#284149"],
        [0.48, "#475d60"],
        [0.61, "#4a5c60"],
        [0.74, "#344952"],
        [1, "#111e2b"],
      ],
      0.4,
      0,
      0.54,
      1,
    ) +
    lin(
      "timber",
      [
        [0, "#3b393e"],
        [0.19, "#514347"],
        [0.54, "#624b49"],
        [0.86, "#4b3d40"],
        [1, "#302d36"],
      ],
      0.3,
      0,
      0.64,
      1,
    ) +
    lin(
      "fender",
      [
        [0, "#83594c"],
        [0.23, "#a27155"],
        [0.46, "#775047"],
        [0.72, "#493b42"],
        [0.91, "#36323b"],
        [1, "#262932"],
      ],
      0,
      0.05,
      1,
      0.08,
    ) +
    lin(
      "cornicegold",
      [
        [0, "#bd8e63"],
        [0.22, "#e4b579"],
        [0.45, "#97745b"],
        [0.78, "#5d5352"],
        [1, "#5a5050"],
      ],
      0,
      0,
      1,
      0,
    ) +
    lin(
      "cabinet",
      [
        [0, "#443b3e"],
        [0.12, "#423c41"],
        [0.49, "#282d38"],
        [1, "#191e29"],
      ],
      0,
      0.2,
      1,
      0.68,
    ) +
    lin(
      "mirror",
      [
        [0, "#26313c"],
        [0.26, "#39434b"],
        [0.47, "#37434c"],
        [0.65, "#293743"],
        [1, "#1b2632"],
      ],
      0.2,
      0,
      0.71,
      1,
    ) +
    rad(
      "bulbglass",
      [
        [0, "#888785"],
        [0.25, "#676768"],
        [0.53, "#41424b"],
        [0.79, "#282a35"],
        [0.93, "#504a4d"],
        [1, "#43404a"],
      ],
      0.31,
      0.24,
      0.85,
    ) +
    rad(
      "liveglass",
      [
        [0, "#fffee9"],
        [0.49, "#fff2c6"],
        [0.71, "#ffe5a7"],
        [0.9, "#efb06d"],
        [1, "#c48862"],
      ],
      0.42,
      0.35,
      0.68,
    ) +
    glow("amber", "#ffbd78") +
    glow("veil", "#18202d") +
    glow("tungsten", "#e59460");
  let b = R(0, 0, 1000, 562.5, use("evening"));
  b +=
    pt.wash(210, 147, 390, 292, "#d79e78", 0.58, -12) +
    pt.wash(303, 271, 340, 168, "#729291", 0.4, -8) +
    pt.wash(500, 440, 410, 210, "#152333", 0.9, -3);
  // Blue hour beyond the pavilion. Filtered irregular crowns merge with the veil.
  let skyline = [[0, 403]];
  for (let x = -15; x <= 560; x += 3.6) {
    let y =
      402 -
      7 * cos(x * 0.028) -
      4 * sin(x * 0.07) -
      18 * Math.exp(-((x - 48) ** 2) / 600) -
      10 * Math.exp(-((x - 427) ** 2) / 430);
    skyline.push([x, y - rng() * 5.4]);
  }
  skyline.push([560, 566], [0, 566]);
  b += pt.blur(P(pathPts(skyline, true), "#253842", 'opacity=".77"'), 1.6);
  b +=
    pt.blur(S("M -10 411 Q 248 407 533 395", "#7c8581", 1.4, 0.4), 0.7) +
    S("M -10 445 Q 295 434 550 407", "#23333d", 2, 0.67);
  for (let x = -15; x < 521; x += 39)
    b += R(x, 409 - x * 0.023, 1.9, 48, "#25353d");
  // A few recessed railings, intermittently visible through the glaze of distance.
  b +=
    pt.wash(260, 416, 310, 35, "#85928b", 0.17) +
    pt.wash(179, 481, 510, 112, "#172332", 0.92);
  b += pt.wash(24, 292, 155, 291, "#293644", 0.35, -4);
  // Reflected light under the cabinet falls across its deep, stepped plinth.
  b +=
    P("M 529 456 Q 792 424 1030 479 L 1030 529 Q 793 482 529 496Z", "#242b36") +
    pt.band("M 534 483 Q 795 453 1030 505", "#292c35", 9, 2, 0.62);
  const drum = "M 529 47 Q 776 16 1025 39 L 1025 521 Q 801 466 528 475Z";
  b += P(drum, use("cabinet"));
  let bays = "";
  for (let j = 0; j < 6; j++) {
    const x = 535 + j * 99,
      shift = (j - 2.1) ** 2 * 1.7 - j * 1.8;
    let reflect = "M 9 101 Q 44 83 80 97 L 80 297 Q 45 290 9 303Z";
    let panel =
      P("M 1 76 Q 41 54 89 72 L 89 361 Q 44 355 1 363Z", "#242934") +
      P("M 5 80 Q 43 61 85 76 L 85 328 Q 46 325 5 332Z", "#544b4c") +
      P("M 7 84 Q 43 64 83 80 L 83 321 Q 45 318 7 326Z", use("cabinet")) +
      P(reflect, use("mirror"), 'stroke="#222b35" stroke-width="2.1"');
    let glass =
      P("M 1 267 L 93 155 L 93 176 L 19 266Z", "#79878b", 'opacity=".07"') +
      P("M 6 204 L 93 102 L 93 117 L 10 215Z", "#a5a797", 'opacity=".045"') +
      S(`M ${29 - j} 112 L ${29 - j} 303`, "#878178", 2.6, 0.16) +
      S("M 6 247 Q 38 241 86 246", "#182a37", 2, 0.5);
    for (let k = 0; k < 3; k++)
      glass += P(
        `M 9 ${289 + k * 5} Q 45 ${275 + k * 7} 81 ${287 + k * 5} L 83 307 L 8 310Z`,
        ["#26323d", "#222e3b", "#222a35"][k],
        'opacity=".55"',
      );
    panel +=
      pt.clip(reflect, glass) +
      S("M 9 291 L 9 104 Q 42 88 78 98", "#94928c", 0.8, 0.34) +
      S("M 1 343 Q 43 338 88 341", "#8f7160", 1.4, 0.31);
    panel +=
      P(
        "M 10 367 Q 44 360 79 366 L 79 422 Q 44 416 10 422Z",
        "#262b35",
        'stroke="#514449" stroke-width="2"',
      ) + S("M 14 415 L 14 373 Q 46 369 75 372", "#ac8f76", 1, 0.2);
    panel +=
      G(scallop(46, 72, 0.41, 0), "", 'opacity=".18"') +
      R(90, 61, 6, 373, "#222833") +
      R(91, 68, 1.2, 353, "#6d615c");
    bays += G(panel, `translate(${x} ${shift})`);
  }
  b += pt.clip(
    drum,
    bays +
      pt.wash(942, 262, 391, 355, "#131c29", 0.44, -10) +
      S("M 522 445 Q 771 413 1030 457", "#181e2a", 13) +
      S("M 522 440 Q 771 408 1030 452", "#685952", 2.6) +
      S("M 522 445 Q 771 413 1030 457", "#574b4b", 1.6) +
      pt.wash(810, 224, 350, 319, "#141d2a", 0.53),
  );
  // Slender framing posts turn behind the horse; they end on the deck.
  for (const [j, t] of [-1.03, -0.53, 0.47, 0.99].entries()) {
    let [x, , z] = ring(t, 0, 667),
      post =
        R(x - 3.5, -20, 7, 507, "#292c35") +
        R(x - 2.4, 0, 1.35, 485, "#71665d") +
        R(x + 0.7, 0, 1, 485, "#444249");
    for (let y of [90, 104, 444, 460])
      post += R(x - 4.8, y, 9.6, 2.3, "#544f4e");
    b += G(post, sc.mat(z), `opacity="${j === 1 ? 0.78 : 0.6}"`);
  }
  // The disk mask keeps the projected body shadow and the plank joints on the floor.
  const floor = angles(-pi, pi, 180).map((t) => ring(t, 488, 773));
  const floorD = pathPts(floor.map(proj), true);
  let deck = P(floorD, use("timber"));
  for (const t of angles(-1.4, 1.4, 38)) {
    const pts = [[475, 488, -672], ring(t, 488, 773)];
    deck +=
      line(pts, "#272631", 1.15, 0.85) +
      line(
        [[476, 488, -672], ring(t + 0.0017, 488, 773)],
        "#937359",
        0.8,
        0.41,
      );
  }
  for (let rr of [445, 558, 682, 758])
    deck +=
      line(arc(461, rr), "#282733", 1.3, 0.65) +
      line(arc(461.8, rr), "#847064", 0.7, 0.45);
  const lastLamp = ls.filter((l) => l.on).at(-1);
  if (lastLamp) {
    const light = lastLamp.p;
    let shadowPts = [
      [386, 269, 7],
      [458, 301, -3],
      [626, 275, 3],
    ].map((v) => {
      let t = (488 - light[1]) / (v[1] - light[1]);
      return proj([
        light[0] + t * (v[0] - light[0]),
        488,
        light[2] + t * (v[2] - light[2]),
      ]);
    });
    deck += pt.blur(S(pathPts(shadowPts), "#211c2b", 13, 0.36), 4.8);
  }
  deck += pt.wash(594, 558, 260, 21, "#201f2b", 0.72, -6);
  // Soft grain of the stained boards, sparse metal plugs along the edge.
  for (let i = 0; i < 190; i++) {
    let x = rng() * 1070 - 20,
      y = 477 + rng() * 99,
      l = 2 + rng() * 15;
    deck += S(
      `M ${x} ${y} q ${l * 0.3} -.6 ${l} -.4`,
      i % 3 ? "#231f28" : "#c79a74",
      0.34 + rng() * 0.34,
      0.13 + rng() * 0.14,
    );
  }
  for (let t of angles(-0.91, 1.22, 35)) {
    let [x, y] = proj(ring(t, 488, 752));
    deck +=
      E(x, y, 1.55, 0.59, "#25252d") +
      E(x - 0.2, y - 0.25, 0.73, 0.32, "#a18772");
  }
  b += pt.clip(floorD, deck) + line(arc(461, 773), "#998579", 1, 0.47);
  // Underside and fascia of the sweeping circular light rail.
  const underside = [...arc(90, 788), ...arc(82, 695).reverse()];
  b += fill(underside, "#322f36");
  for (let r of [708, 736, 767]) b += line(arc(85, r), "#585051", 1.5, 0.73);
  for (let t of angles(-1.1, 1.52, 26))
    b += line([ring(t, 117, 785), ring(t, 108, 690)], "#252833", 2, 0.75);
  let fascia = [...arc(-62), ...arc(88).reverse()];
  b += fill(fascia, use("fender"));
  for (const [y, r, col, w] of [
    [37, 786, "#403640", 3],
    [40, 786, "#99725c", 2.8],
    [44, 786, "#c29972", 1.05],
    [48, 786, "#332e36", 3.6],
    [52, 787, "#69504a", 4.4],
    [54, 789, use("cornicegold"), 2.8],
    [85, 788, "#422e35", 5.2],
    [87, 791, use("cornicegold"), 3],
    [90, 790, "#674e49", 2],
    [92, 789, "#242731", 3.7],
  ])
    b += line(arc(y, r), col, w);
  function tangent(t, y, r) {
    let a = proj(ring(t, y, r)),
      u = proj(ring(t + 0.001, y, r)),
      v = proj(ring(t, y + 1, r));
    return `matrix(${[(u[0] - a[0]) / (r * 0.001), (u[1] - a[1]) / (r * 0.001), v[0] - a[0], v[1] - a[1], a[0], a[1]].map(n).join(" ")})`;
  }
  // Paired carved leaves are placed between sockets, with deeper relief above.
  for (const [i, t] of angles(-1.51, 1.49, 35).entries()) {
    const lit = i < 15,
      orn = G(
        fillet(-1, 1, 0.72, true) + fillet(1, 1, 0.72) + scallop(0, 2, 0.6),
        tangent(t, 51, 788),
        `opacity="${lit ? 0.53 : 0.25}"`,
      );
    b += orn;
  }
  for (let i = 0; i < ls.length - 1; i++) {
    let t = (ls[i].t + ls[i + 1].t) / 2;
    b += G(
      P(
        "M -17 0 Q -11 -2 -7 -1 Q -4 -4 0 -3 Q 4 -4 7 -1 Q 11 -2 17 0 Q 8 2 4 1 Q 0 5 -4 1 Q -10 2 -17 0Z",
        use("gold"),
      ) + E(0, -0.4, 1.6, 1.5, "#4e4948"),
      tangent(t, 99, 790),
      `opacity="${i < 11 ? 0.4 : 0.22}"`,
    );
  }
  // A long shadow falls along the unpowered sector rather than across the warm bulbs.
  b += pt.clip(
    pathPts(fascia.map(proj), true),
    pt.wash(936, 51, 520, 148, "#222331", 0.53, 0),
  );
  for (const { p, on, t } of ls) {
    let [x, y] = proj(p),
      r = 5.45 * cam.zoom;
    b +=
      E(x + 0.7, y + 1.45, r * 1.52, r * 1.45, "#2c2931", 'opacity=".81"') +
      E(x, y, r * 1.43, r * 1.34, use("cornicegold")) +
      E(x, y, r * 1.25, r * 1.2, "#45404a") +
      E(
        x - 0.15,
        y - 0.26,
        r * 1.08,
        r * 1.08,
        on ? use("liveglass") : use("bulbglass"),
      );
    if (on) {
      b +=
        E(x, y, r * 7.2, r * 7.2, use("tungsten")) +
        E(x, y, r * 3.4, r * 3.4, use("amber")) +
        E(x, y, r * 0.85, r * 0.85, use("liveglass")) +
        S(
          `M ${x - r * 0.33} ${y + r * 0.23} q ${r * 0.19} ${-r * 0.72} ${r * 0.31} -.6 q ${r * 0.16} ${-r * 0.51} ${r * 0.29} -.65`,
          "#fffee1",
          1.3,
        );
    } else
      b +=
        S(
          `M ${x - r * 0.63} ${y - r * 0.11} q ${r * 0.07} ${-r * 0.59} ${r * 0.61} ${-r * 0.55}`,
          "#c1b8a6",
          0.88,
          0.71,
        ) +
        S(
          `M ${x - r * 0.23} ${y + r * 0.67} q ${r * 0.28} ${-r * 0.8} ${r * 0.45} -.2`,
          "#77717a",
          0.52,
          0.7,
        );
  }
  // The support is keyed through the saddle frame. A rib winds round its cylinder.
  const px = 508,
    top = 82;
  let post = R(px - 5.8, top, 11.6, 488 - top, use("pole"));
  let flutes = "";
  for (let j = 0; j < 31; j++) {
    let y = top + j * 14.5,
      d = `M ${px - 6} ${y + 10} C ${px - 4} ${y + 5} ${px + 3} ${y + 4} ${px + 6} ${y - 1}`;
    flutes +=
      S(d, "#795648", 1.8, 0.91) +
      G(S(d, "#ffdb9b", 0.93, 0.87), "translate(0 1.13)");
  }
  post += pt.clip(`M ${px - 5.8} ${top}h11.6v${488 - top}h-11.6z`, flutes);
  function ferrule(y, wide) {
    let x = px - wide;
    return (
      E(px, y + 7, wide + 1.2, 2.6, "#554549") +
      R(x, y, wide * 2, 6.2, use("pole")) +
      E(px, y, wide, 2.2, "#c7a57c") +
      E(px, y - 1.15, wide - 0.8, 1.6, "#856b59") +
      S(
        `M ${x + 0.3} ${y + 4.3} q ${wide} 3 ${2 * wide - 0.6} -.1`,
        "#dfb786",
        0.84,
      )
    );
  }
  post +=
    ferrule(87, 9) + ferrule(198, 6.7) + ferrule(343, 7.4) + ferrule(471, 7.3);
  post +=
    pt.wash(px + 8, 488, 24, 3.8, "#241e28", 0.91, -1) +
    E(px + 6, 488, 17, 2.45, "#32282f") +
    E(px, 487.2, 15, 3.7, "#705851") +
    E(px, 485.8, 14.9, 3.35, use("gold")) +
    ferrule(478, 8.4) +
    stud(px - 11.1, 485.7, 1) +
    stud(px + 10.6, 486.1, 0.96);
  b += G(post, sc.mat(0), 'id="mounting-pole"');
  return b;
}
module.exports = { pavilion };
