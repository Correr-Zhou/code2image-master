'use strict';
const fs = require('node:fs');
const path = require('node:path');
const {Resvg} = require('@resvg/resvg-js');
const {fontPath} = require('./font-assets.cjs');
const {makePoster} = require('./draw.cjs');
const args=process.argv.slice(2);
function argument(name, fallback) {
  const i=args.indexOf(name);
  if(i<0) return fallback;
  if(!args[i+1] || args[i+1].startsWith('--')) throw Error(`Missing value after ${name}`);
  return args[i+1];
}
const settings=JSON.parse(fs.readFileSync(argument('--params',path.join(__dirname,'parameters.json')),'utf8'));
const editedSvg=argument('--input-svg');
const svg=editedSvg ? fs.readFileSync(editedSvg,'utf8') : makePoster(settings,!args.includes('--construction'));
const svgPath=argument('--svg');
if (svgPath) fs.writeFileSync(svgPath,svg);
const renderer=new Resvg(svg,{
  font:{loadSystemFonts:false,fontFiles:[fontPath('assets/DejaVuSans.ttf')]},
});
fs.writeFileSync(argument('--out','rendered.png'),renderer.render().asPng());
