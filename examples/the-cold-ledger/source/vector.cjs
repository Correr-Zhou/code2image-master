// SVG utilities. The document keeps type as text and every line and fill as vector geometry.
const fs = require('node:fs');
const { fontFiles } = require('./font-assets.cjs');
const { Resvg } = require('@resvg/resvg-js');

function xml(value) {
  return String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
}

function attrs(fields) {
  return Object.entries(fields)
    .filter(([, value]) => value !== undefined)
    .map(([key, value]) => ` ${key}="${xml(value)}"`).join('');
}

function text(x, y, size, content, fill, typography = {}) {
  const { display, italic, bold, anchor, tracking } = typography;
  return `<text${attrs({ x, y, fill, 'font-family': display ? 'Liberation Serif' : 'Liberation Sans',
    'font-size': size, 'font-weight': bold ? 'bold' : 'normal', 'font-style': italic ? 'italic' : 'normal',
    'text-anchor': anchor, 'letter-spacing': tracking })}>${xml(content)}</text>`;
}

function rect(x, y, width, height, fill, options = {}) {
  return `<rect${attrs({ x, y, width, height, fill, ...options })}/>`;
}

function line(x1, y1, x2, y2, stroke, width = 1, options = {}) {
  return `<line${attrs({ x1, y1, x2, y2, stroke, 'stroke-width': width, ...options })}/>`;
}

function curve(d, fill, options = {}) {
  return `<path${attrs({ d, fill, ...options })}/>`;
}

function group(id, contents, transform) {
  return `<g${attrs({id, transform})}>\n${contents}\n</g>`;
}

function render(svg, fileStem, width = 2560) {
  fs.writeFileSync(fileStem + '.svg', svg);
  const png = new Resvg(svg, { font: { loadSystemFonts: false, fontFiles: fontFiles('type') },
    fitTo: { mode: 'width', value: width } }).render().asPng();
  fs.writeFileSync(fileStem + '.png', png);
}

module.exports = { text, rect, line, curve, group, render, xml };
