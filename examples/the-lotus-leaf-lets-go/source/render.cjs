/* Regenerate the editable vector painting and its lossless publication image. */
const fs = require('node:fs'), nodePath = require('node:path'), {Resvg} = require('@resvg/resvg-js');
const S = require('./geometry.cjs'), {makeLeaf} = require('./leaf.cjs'),
      {makeFly} = require('./dragonfly.cjs');
const {water, grain} = require('./water.cjs'), {bead} = require('./bead.cjs'),
              {defsBase, waterDef} = require('./painting.cjs');
const {title} = require('./parameters.json');

function paint() {
  const w = water(), l = makeLeaf(), f = makeFly(), b = bead(), paper = grain();
  const leaf = l.art.replace('<g id="leaf-venation"', paper.mineral + '<g id="leaf-venation"');
  const defs = defsBase + waterDef + w.defs + l.defs + b.defs + f.defs + paper.defs;
  const name = title.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
  return S.doc(defs, w.art + leaf + b.art + f.art + paper.substrate)
      .replace('<defs>', '<title>' + name + '</title><defs>')
      .replaceAll('><', '>\n<');
}
const png = nodePath.resolve(process.argv[2] || '../final.png'), svgPath = process.argv[3];
const svg = paint();
if (/NaN|Infinity/.test(svg)) throw Error('Non-finite geometry');
if (svgPath) fs.writeFileSync(svgPath, svg);
fs.writeFileSync(png, new Resvg(svg).render().asPng());
