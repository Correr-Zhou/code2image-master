const { title } = require('./letters.cjs');

function escapeText(value) {
  return String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;').replaceAll('"', '&quot;');
}

function rectangle(x, y, width, height, fill) {
  return `<rect x="${x}" y="${y}" width="${width}" height="${height}" fill="${fill}"/>`;
}

// Each advancing front is a slice of an annulus. Radial cuts produce flat,
// optically sharp terminals, even as the silhouettes change size.
function annularBand(cx, cy, radius, thickness, start, end) {
  function point(r, degrees) {
    const radians = degrees * Math.PI / 180;
    const x = cx + r * Math.cos(radians);
    const y = cy + r * Math.sin(radians);
    return `${x.toFixed(4)} ${y.toFixed(4)}`;
  }
  const inner = radius - thickness;
  const sweep = end > start ? 1 : 0;
  return `<path d="M ${point(radius,start)}
    A ${radius} ${radius} 0 0 ${sweep} ${point(radius,end)}
    L ${point(inner,end)}
    A ${inner} ${inner} 0 0 ${1-sweep} ${point(inner,start)} Z"/>`;
}

function outgoingSound(outgoing, wall, color) {
  const y = wall.reflectionY;
  const { sourceX, sourceRadius, sweepDegrees, fronts } = outgoing;
  const distance = wall.x - sourceX;
  const waves = fronts.map(({ position, radius, thickness }) => {
    const edge = sourceX + position * distance;
    return annularBand(edge - radius, y, radius, thickness, -sweepDegrees, 0);
  });
  return `<g id="outgoing-sound" fill="${color}">
    <circle id="source" cx="${sourceX}" cy="${y}" r="${sourceRadius}"/>
    ${waves.join('\n    ')}
  </g>`;
}

function reflectedSound(echo, wall, color) {
  const waves = echo.fronts.map(({ left, down, radius, thickness }) => {
    // The first arc is tangent to the upper train at the reflection point.
    const cx = wall.x - left;
    const cy = wall.reflectionY + down + radius;
    return annularBand(cx, cy, radius, thickness, -90, -90 - echo.sweepDegrees);
  });
  return `<g id="reflected-sound" fill="${color}">\n    ${waves.join('\n    ')}\n  </g>`;
}

function footerLine(footer, right, color) {
  return `<g id="exhibition-information" fill="${color}">
    ${rectangle(footer.x, footer.ruleY, right-footer.x, footer.ruleWeight, color)}
    <g font-family="Liberation Sans" font-weight="700" letter-spacing="${footer.tracking}">
      <text x="${footer.x}" y="${footer.baseline}" font-size="${footer.descriptionSize}">${escapeText(footer.description)}</text>
      <text x="${right}" y="${footer.baseline}" font-size="${footer.dateSize}" text-anchor="end">${escapeText(footer.date)}</text>
    </g>
  </g>`;
}

function draw(parameters) {
  const { canvas, palette, wall, outgoing, footer } = parameters;
  const heading = parameters.title.lines.map(line =>
    title(line.text, line.x, line.top, line.capHeight, palette.ink, parameters.title.tracking)
  );
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${canvas.width}" height="${canvas.height}" viewBox="0 0 1600 900" role="img" aria-labelledby="poster-title">
  <title id="poster-title">${escapeText(parameters.title.lines.map(line => line.text).join(' '))}</title>
  <g id="paper">${rectangle(0,0,1600,900,palette.paper)}</g>
  <g id="headline">\n    ${heading.join('\n    ')}\n  </g>
  ${outgoingSound(outgoing, wall, palette.sound)}
  ${reflectedSound(parameters.return, wall, palette.ink)}
  <g id="reflecting-wall">${rectangle(wall.x, wall.top, wall.width, wall.bottom-wall.top, palette.ink)}</g>
  ${footerLine(footer, wall.x+wall.width, palette.ink)}
</svg>
`;
}
module.exports = { draw };
