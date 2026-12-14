const { P, S, E, G, use } = require("./paint.cjs");
const { tackDefs, saddle, face, reins } = require("./tack.cjs");
const { enamel, farLegs, hoof } = require("./enamel.cjs");
const { mane, tail, taper } = require("./fluting.cjs");
const h = require("./horse-shapes.cjs");
function horse(sc, ls, pt, params) {
  tackDefs(pt, params);
  const lay = (z, s, id) => G(s, sc.mat(z), `id="${id}"`);
  const named = (id, drawing) => `<g id="${id}">${drawing}</g>`;
  let coat =
    enamel(pt, sc, ls, params) +
    hoof(pt, h.boots[0], false) +
    hoof(pt, h.boots[2], false);
  coat +=
    S("M 269 362 Q 278 369 286 363", "#9f8182", 2.8) +
    S("M 728 410 Q 739 414 746 405", "#a28f97", 2.2);
  const hoofCut = [
    [h.boots[0], "M 253 387 Q 265 385 278 375", "M 263 374 L 258 383"],
    [h.boots[2], "M 729 428 Q 738 430 751 415", "M 737 416 L 732 424"],
  ];
  for (const [outline, sole, flute] of hoofCut)
    coat += pt.clip(
      outline,
      pt.band(sole, "#403944", 2.4, 0.6, 0.87) +
        S(sole, "#c0a69e", 0.75, 0.76) +
        S(flute, "#d4c0aa", 0.82, 0.82),
    );
  const front = face(pt, ls);
  const cast = pt.clip(
    h.skin,
    G(
      pt.blur(
        P(
          "M 311 148 C 372 147 362 248 433 253 Q 456 263 473 248 Q 419 222 399 191 Q 362 139 311 148Z",
          "#83606e",
          'opacity=".61"',
        ),
        2.5,
      ),
      "translate(1.8 3.3)",
    ),
  );
  return (
    lay(-20, farLegs(pt), "far-legs") +
    lay(-1, tail(pt), "tail") +
    lay(
      8,
      named("enamel-and-hooves", coat + cast) +
        named("saddle-and-harness", saddle(pt, ls, params)) +
        named("carved-mane", mane(pt)) +
        named("head-and-bridle", front) +
        named("rein", reins()),
      "near-side",
    )
  );
}
module.exports = { horse };
