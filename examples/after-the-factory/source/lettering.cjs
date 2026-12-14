// Original cut display capitals. Paths use a 100-unit cap height and even/odd counters.
// The beveled middle bars and open C terminals share one shear direction.
const letters = {
  A: [68, 'M0 100 17.7 0H50.7L68.6 100H44.6L41.4 79H26.2L23 100Z M28.7 61.5H38.8L33.6 23Z'],
  F: [54, 'M0 0H54V18.8H24V42.4H50.2L46.5 61.1H24V100H0Z'],
  T: [62, 'M0 0H62V19.2H43V100H19V19.2H0Z'],
  E: [55, 'M0 0H54V18.7H24V40.1H50L46.4 58.5H24V80.5H55V100H0Z'],
  R: [66, 'M0 0H34.9C53.8 0 62.1 8.2 62.1 25.5V35.7C62.1 48.1 58.8 54.4 49 58.4L66 100H39.5L26.2 63.4H24V100H0Z M24 17.8V46.1H29.3C35.8 46.1 38.7 42.9 38.7 36.1V27.7C38.7 20.6 36.1 17.8 29.1 17.8Z'],
  H: [65, 'M0 0H24V39.5H41V0H65V100H41V59.2H24V100H0Z'],
  C: [65, 'M33.5 -1C54.1 -1 64.2 9.5 64.2 29.8V35.8L40.5 40.1V29.6C40.5 21.8 38.2 17.9 32.4 17.9C26.6 17.9 24.1 21.7 24.1 29.7V70.6C24.1 78.7 26.6 82.2 32.5 82.2C38.3 82.2 40.7 78.7 40.7 70.3V62.9L65 58.5V69.6C65 90.2 54.5 101 32.3 101C10.7 101 -.2 90.5 -.2 70V30.7C-.2 9.5 11 -1 33.5 -1Z'],
  O: [66, 'M33 -.95C55 -.95 66.4 9.1 66.4 30.7V69.2C66.4 90.8 55.5 100.95 33 100.95C10.6 100.95 -.4 90.8 -.4 69.2V30.7C-.4 9.1 10.8 -.95 33 -.95Z M33 17.9C26.8 17.9 24 21.6 24 29.4V70.6C24 78.6 26.8 82.1 33 82.1C39.6 82.1 42 78.6 42 70.6V29.4C42 21.6 39.3 17.9 33 17.9Z'],
  Y: [67, 'M-.5 0H24.9L33.4 35.1L42 0H67.6L45.2 59.3V100H21.3V59.3Z'],
  ' ': [20, '']
};

// Optical pair adjustments before the line is fit to its measured ink box.
const kerning = { AF: -1.2, FA: -5.3, FT: -1.2, TE: -1.5, CT: 0.6, TO: -2.2, OR: 0.7, RY: -3.1 };
function titlePath(word, x, y, width, height, color, tracking) {
  let advance = 0;
  let previous = '';
  const paths = [];
  for (const character of word) {
    if (!letters[character]) throw new Error('Add a display outline for '+character+' in lettering.cjs');
    const [glyphWidth, outline] = letters[character];
    advance += kerning[previous + character] || 0;
    if (outline) paths.push(`<path data-letter="${character}" transform="translate(${advance.toFixed(2)} 0)" d="${outline}"/>`);
    advance += glyphWidth + tracking;
    previous = character;
  }
  const scaleX = width / (advance - tracking);
  return `<g aria-label="${word}" fill="${color}" fill-rule="evenodd" transform="translate(${x} ${y}) scale(${scaleX} ${height/100})">\n${paths.join('\n')}\n</g>`;
}
module.exports = { titlePath };
