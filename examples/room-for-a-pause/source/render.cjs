'use strict';

const fs = require('node:fs');
const { Resvg } = require('@resvg/resvg-js');
const { line } = require('./lettering.cjs');
const { headLeft, headRight } = require('./profile.cjs');
const { paper, ink, mark, title } = require('./parameters.json');

// Logical coordinates are half the final pixel dimensions. Keep the opening
// and the title in register when scaling or moving the two upright shapes.
const openingAdjustment = mark.opening - 26;
const markWidth = 136 + openingAdjustment;
const titleX = mark.left + markWidth * mark.scale + title.interval;
const titleY = mark.top + title.topFromMark;
const letters = line(title.words, titleX, titleY, title.capHeight, {
  color: ink, tracking: title.tracking, stroke: title.stroke, wordSpace: title.wordSpace
});

const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440"
    viewBox="0 0 1280 720" role="img" aria-labelledby="title">
  <title id="title">ROOM FOR A PAUSE</title>
  <rect id="paper" width="1280" height="720" fill="${paper}"/>
  <g id="pause" fill="${ink}" transform="translate(${mark.left} ${mark.top}) scale(${mark.scale})">
    <path id="nape" d="${headLeft}"/>
    <path id="brow-to-chin" transform="translate(${openingAdjustment} 0)" d="${headRight}"/>
  </g>
  <g id="lettering">
    ${letters}
  </g>
</svg>
`;

const [pngPath = 'rendered.png', svgPath] = process.argv.slice(2);
if (svgPath) fs.writeFileSync(svgPath, svg);
const raster = new Resvg(svg, { font: { loadSystemFonts: false } }).render();
fs.writeFileSync(pngPath, raster.asPng());
