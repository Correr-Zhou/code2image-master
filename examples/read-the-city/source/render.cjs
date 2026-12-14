const fs = require('node:fs');
const path = require('node:path');
const { Resvg } = require('@resvg/resvg-js');
const { fontPath } = require('./font-assets.cjs');
const parameters = require('./parameters.json');

function escapeXml(value) {
  return String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;').replaceAll('"', '&quot;');
}

function typeLine(style, words, x, y, shifts) {
  const dx = shifts ? ' dx="' + shifts.join(' ') + '"' : '';
  return '<text x="' + x + '" y="' + y + '"' + dx +
    ' font-size="' + style.size + '" font-weight="' + style.weight +
    '" letter-spacing="' + style.tracking + '">' + escapeXml(words) + '</text>';
}

function drawRoute(route, palette) {
  const [cx, cy] = route.center;
  const bands = [];
  for (let lane = 0; lane < route.lanes; lane++) {
    const radius = route.outerRadius - lane * route.pitch;
    if (radius <= route.width / 2) throw new Error('The inner radius must clear half a stroke.');
    const d = [
      'M', cx - radius, route.startY,
      'V', cy,
      'A', radius, radius, 0, 0, 0, cx, cy + radius,
      'H', route.endX
    ].join(' ');
    bands.push('<path d="' + d + '"/>');
  }
  const innerRadius = route.outerRadius - (route.lanes - 1) * route.pitch;
  const topLaneY = cy + innerRadius;
  // The paper-colored sign is inscribed inside the leading lane.
  const tip = route.endX - route.arrow.inset;
  const tail = tip - route.arrow.length;
  const half = route.arrow.height / 2;
  const shoulder = tip - half;
  const stemHalf = route.arrow.height * 0.14;
  const head = [
    [tail, -stemHalf], [shoulder, -stemHalf], [shoulder, -half],
    [tip, 0], [shoulder, half], [shoulder, stemHalf], [tail, stemHalf]
  ].map(([x,y]) => [x, y + topLaneY].join(',')).join(' ');
  const arrow = '<polygon id="direction" points="' + head + '" fill="' + palette.paper + '"/>';
  return {
    markup: '<g id="route" fill="none" stroke="' + palette.vermilion +
      '" stroke-width="' + route.width + '" stroke-linecap="butt">\n' +
      bands.join('\n') + '\n</g>\n' + arrow,
    arrivalY: topLaneY - route.width / 2
  };
}

function makePoster(p) {
  const { canvas, palette, title, topic, route, event } = p;
  const { markup, arrivalY } = drawRoute(route, palette);
  const subject = topic.lines.map((words, line) =>
    typeLine(topic, words, topic.x, topic.baseline + line * topic.leading,
      topic.opticalShifts?.[line])
  ).join('\n');
  const arrival = [event.date, event.place].map(style =>
    typeLine(style, style.words, event.x + style.inset, arrivalY + style.belowRule)
  ).join('\n');

  return `<svg xmlns="http://www.w3.org/2000/svg" width="${canvas.width}" height="${canvas.height}" viewBox="${canvas.viewBox.join(' ')}">
<rect id="paper" width="100%" height="100%" fill="${palette.paper}"/>
<g fill="${palette.ink}" font-family="${escapeXml(p.typeface)}">
<g id="title">
${typeLine(title, title.words, title.x, title.baseline, title.opticalShifts)}
</g>
${markup}
<g id="lecture-topic">
${subject}
</g>
<g id="event">
<rect x="${event.x}" y="${arrivalY}" width="${event.right - event.x}" height="${event.ruleWeight}"/>
${arrival}
</g>
</g>
</svg>\n`;
}

// An SVG supplied on the command line can contain direct vector-editor changes.
const [output = 'final.png', inputSvg] = process.argv.slice(2);
const svg = inputSvg ? fs.readFileSync(inputSvg, 'utf8') : makePoster(parameters);
const fonts = ['Bold', 'Regular'].map(weight =>
  fontPath('fonts/LiberationSans-' + weight + '.ttf')
);
const rendered = new Resvg(svg, { font: { loadSystemFonts: false, fontFiles: fonts } }).render();
fs.writeFileSync(output, rendered.asPng());
if (!inputSvg) fs.writeFileSync(path.join(__dirname, 'poster.svg'), svg);
