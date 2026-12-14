'use strict';

// Original centerline lettering, in units of one tenth of the cap height.
// Flat stroke endings, with small optical overshoots on round letters.
const letters = {
  R: [7.8,
    'M0 10V0H3.4C5.62 0 7.02 1.02 7.02 2.84C7.02 4.65 5.56 5.68 3.23 5.68H0.05 ' +
    'M3.47 5.65C4.74 7.13 5.95 9.26 7.71 10.05'],
  O: [8.7,
    'M4.37 -.14C1.55 -.14 .02 1.92 .02 5C.02 8.13 1.57 10.14 4.34 10.14' +
    'C7.13 10.14 8.68 8.06 8.68 4.97C8.68 1.87 7.11 -.14 4.37 -.14Z'],
  M: [9.6, 'M0 10V0L4.78 7.64L9.6 0V10'],
  F: [6.55, 'M0 10V0H6.55 M0 4.88H5.55'],
  A: [8.9, 'M0 10L4.38 -.10L8.9 10 M1.64 6.34H7.26'],
  P: [6.95,
    'M0 10V0H3.2C5.72 0 6.95 1.13 6.95 3.05C6.95 5.01 5.58 6.16 3.02 6.16H.05'],
  U: [7.9,
    'M0 0V6.02C0 8.65 1.35 10.14 3.93 10.14C6.48 10.14 7.9 8.64 7.9 6.02V0'],
  S: [7.15,
    'M6.67 1.03C5.84 .25 4.69 -.15 3.47 -.15C1.49 -.15 .19 .88 .19 2.41' +
    'C.19 5.55 6.97 4.63 6.97 7.64C6.97 9.16 5.61 10.16 3.53 10.16' +
    'C2.07 10.16 .85 9.67 -.02 8.72'],
  E: [6.6, 'M6.53 0H0V10H6.6 M0 4.8H5.53']
};

const kerning = { RO: -.14, OO: -.12, OM: .04, FO: -.22, PA: -.72, AU: -.16 };

function line(value, x, y, height, { tracking, stroke, color, wordSpace }) {
  const paths = [];
  let position = 0;
  let previous = '';
  for (const ch of value) {
    if (ch === ' ') {
      position += wordSpace;
    } else {
      if (!letters[ch]) throw new Error('Missing drawn letter: ' + ch);
      const [width, contour] = letters[ch];
      position += kerning[previous + ch] ?? 0;
      paths.push(`<path transform="translate(${position.toFixed(3)} 0)" d="${contour}"/>`);
      position += width + tracking;
    }
    previous = ch;
  }
  return `<g aria-label="${value}" transform="translate(${x} ${y}) scale(${height / 10})"
       fill="none" stroke="${color}" stroke-width="${stroke}" stroke-linejoin="round"
       stroke-linecap="butt">\n      ${paths.join('\n      ')}\n    </g>`;
}

module.exports = { line };
