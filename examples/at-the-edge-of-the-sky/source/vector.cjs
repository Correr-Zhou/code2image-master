// SVG primitives in a 1280 × 720 layout, drawn at twice that scale for print.
const fs = require('node:fs');
const {Resvg} = require('@resvg/resvg-js');

const n = value => Number(value.toFixed(3));

function path(d, fill, attributes = '') {
  return `<path d="${d}" fill="${fill}" ${attributes}/>`;
}
function rect(x, y, width, height, fill) {
  return `<rect x="${x}" y="${y}" width="${width}" height="${height}" fill="${fill}"/>`;
}
function circle(cx, cy, r, fill) {
  return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${fill}"/>`;
}
function ellipse(cx, cy, rx, ry, fill, attributes = '') {
  return `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="${fill}" ${attributes}/>`;
}
function stroke(d, color, width = 1) {
  return path(d, 'none', `stroke="${color}" stroke-width="${width}"`);
}
function line(x1, y1, x2, y2, color, width = 1) {
  return stroke(`M${x1} ${y1}L${x2} ${y2}`, color, width);
}
function group(markup, id, transform = '') {
  return `<g id="${id}" transform="${transform}">${markup}</g>`;
}
function poly(points, fill) {
  const vertices = points.map(point => point.map(n).join(' '));
  return path('M' + vertices.join('L') + 'Z', fill);
}
function star(x, y, r, color) {
  const d = [
    `M${x} ${y-r}`,
    `Q${x+r*.11} ${y-r*.13} ${x+r*.74} ${y}`,
    `Q${x+r*.11} ${y+r*.13} ${x} ${y+r}`,
    `Q${x-r*.11} ${y+r*.13} ${x-r*.74} ${y}`,
    `Q${x-r*.11} ${y-r*.13} ${x} ${y-r}Z`
  ];
  return path(d.join(''), color);
}
function svg(contents) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 1280 720">${contents}</svg>`
    .replace(/></g, '>\n<') + '\n';
}
function render(markup, file, width) {
  const renderer = new Resvg(markup, {
    fitTo: {mode: 'width', value: width},
    font: {loadSystemFonts: false}
  });
  fs.writeFileSync(file, renderer.render().asPng());
}

module.exports = {n, path, rect, circle, line, stroke, group, poly, ellipse, star, svg, render};
