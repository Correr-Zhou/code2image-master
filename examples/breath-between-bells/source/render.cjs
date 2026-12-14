// Build the native SVG from the original contours, then rasterize the page.
// Usage: node render.cjs output.png [editable-output.svg]
//        node render.cjs output.png --from-svg edited.svg
const fs = require('node:fs');
const path = require('node:path');
const { Resvg } = require('@resvg/resvg-js');
const alphabets = require('./lettering.cjs');
const parameters = require('./parameters.json');

function drawWord(word) {
  const {text, style, x, baseline, width, cap, gaps} = word;
  const chars = Array.from(text);
  const capHeights = Array.isArray(cap) ? cap : chars.map(() => cap);
  const clearances = Array.isArray(gaps) ? gaps : chars.slice(1).map(() => gaps);
  const widths = word.widthFactors || chars.map(() => 1);
  const glyphs = chars.map(char => alphabets[style][char]);
  const naturalWidths = glyphs.map(([units], i) => units * capHeights[i] * widths[i] / 100);
  const inkWidth = width - clearances.reduce((sum, value) => sum + value, 0);
  const fit = inkWidth / naturalWidths.reduce((sum, value) => sum + value, 0);

  let left = x;
  const contours = glyphs.map(([, contour], i) => {
    const verticalScale = capHeights[i] / 100;
    const horizontalScale = verticalScale * widths[i] * fit;
    const transform = `translate(${left} ${baseline - capHeights[i]}) scale(${horizontalScale} ${verticalScale})`;
    const glyph = `    <path id="${text}-${i+1}-${chars[i]}" transform="${transform}" d="${contour}"/>`;
    left += naturalWidths[i] * fit + (clearances[i] || 0);
    return glyph;
  });
  return `  <g id="${text}" aria-label="${text}">\n${contours.join('\n')}\n  </g>`;
}

function buildPoster({paper, ink, words}) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 2560 1440">
<title>Breath Between Bells</title>
<rect id="paper" width="2560" height="1440" fill="${paper}"/>
<g id="lettering" fill="${ink}" fill-rule="evenodd">
${words.map(drawWord).join('\n')}
</g>
</svg>
`;
}

function rasterize(svg) {
  return new Resvg(svg, {font: {loadSystemFonts: false}}).render().asPng();
}

if (require.main === module) {
  const [output = 'render.png', vectorOption, editedSource] = process.argv.slice(2);
  const svg = vectorOption === '--from-svg' ? fs.readFileSync(editedSource, 'utf8') : buildPoster(parameters);
  if (vectorOption && vectorOption !== '--from-svg') {
    fs.writeFileSync(vectorOption, svg);
  }
  fs.writeFileSync(path.resolve(output), rasterize(svg));
}

module.exports = {buildPoster, rasterize};
