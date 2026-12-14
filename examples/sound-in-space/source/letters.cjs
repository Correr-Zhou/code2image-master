// Original headline alphabet in a 100-unit cap-height grid.
// Optical overshoot on round glyphs is deliberate.
const glyphs = {
  S: [78, 'M73 17L58 29C52 21 45 17 36 17C26 17 21 21 21 28C21 35 29 38 42 42C65 49 75 56 75 72C75 90 61 102 39 102C21 102 7 95 0 83L14 69C20 79 29 84 39 84C49 84 55 80 55 73C55 65 47 62 34 58C13 52 2 45 2 29C2 10 17 -2 37 -2C53 -2 66 5 73 17Z'],
  O: [104, 'M52 -2A52 52 0 1 1 52 102A52 52 0 1 1 52 -2ZM52 18A32 32 0 1 0 52 82A32 32 0 1 0 52 18Z'],
  U: [86, 'M0 0H20V57C20 75 28 83 43 83C58 83 66 75 66 57V0H86V58C86 86 70 102 43 102C16 102 0 86 0 58Z'],
  N: [91, 'M0 100V0H19L71 67V0H91V100H72L20 33V100Z'],
  D: [91, 'M0 0H37C70 0 91 19 91 50C91 81 70 100 37 100H0ZM20 19V81H36C57 81 70 70 70 50C70 30 57 19 36 19Z'],
  I: [20, 'M0 0H20V100H0Z'],
  P: [76, 'M0 0H40C62 0 76 12 76 33C76 54 62 67 40 67H20V100H0ZM20 18V49H38C50 49 56 43 56 33C56 23 50 18 38 18Z'],
  A: [96, 'M0 100L38 0H58L96 100H74L66 78H30L22 100ZM36 61H60L48 27Z'],
  C: [96, 'M94 22L77 33C71 23 62 18 51 18C34 18 21 32 21 50C21 68 34 82 51 82C62 82 71 77 78 67L95 78C86 93 70 102 51 102C22 102 0 80 0 50C0 20 22 -2 51 -2C70 -2 85 7 94 22Z'],
  E: [66, 'M0 0H66V18H20V39H59V57H20V82H66V100H0Z']
};
// Pair corrections are measured in the same cap-height units as the outlines.
const kern = { SO: -2, OU: -2, IN: 1.4, ND: 0.5, SP: -1.5, PA: -6, AC: -3, CE: -1 };

function title(text, x, top, capHeight, color, tracking) {
  let cursor = 0;
  let previous = '';
  const paths = [];
  for (const character of text) {
    if (character === ' ') {
      cursor += 31;
      previous = '';
      continue;
    }
    const glyph = glyphs[character];
    if (!glyph) throw new Error('Missing display outline for ' + character);
    const [advance, outline] = glyph;
    cursor += kern[previous + character] || 0;
    paths.push(`<path transform="translate(${cursor.toFixed(2)} 0)" d="${outline}"/>`);
    cursor += advance + tracking;
    previous = character;
  }
  return `<g aria-label="${text}" fill="${color}" fill-rule="evenodd"
      transform="translate(${x} ${top}) scale(${capHeight / 100})">
      ${paths.join('\n      ')}
    </g>`;
}

module.exports = { title };
