import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {Resvg} from '@resvg/resvg-js';
import {continuousPath} from './pen.mjs';
import {passages, start, finish} from './linework.mjs';
const dir=path.dirname(fileURLToPath(import.meta.url));
const p=JSON.parse(fs.readFileSync(path.join(dir,'parameters.json'),'utf8'));
for(const k of ['width','height']){
  if(!Number.isInteger(p[k]) || p[k]<1 || p[k]>16000) throw new Error('Invalid '+k);
}
if(!(p.lineWidth>0 && p.lineWidth<20)) throw new Error('Invalid lineWidth');
for(const k of ['paper','ink','distantInk','edgeInk']){
  if(!/^#[\da-f]{6}$/i.test(p[k])) throw new Error('Invalid color '+k);
}
// A broad, oblique pen makes a fine edge when it travels parallel to the nib.
// Transform the centreline into pen space, then paint it back into paper
// space. Geometry and all contacts stay fixed. The SVG still has one path.
if(!(p.nibAspect>=1 && p.nibAspect<=5 && Number.isFinite(p.nibAngle)))
  throw new Error('Invalid nib settings');
const angle=p.nibAngle*Math.PI/180, co=Math.cos(angle), si=Math.sin(angle);
const wide=Math.sqrt(p.nibAspect), thin=1/wide;
const a=wide*co*co+thin*si*si, b=(wide-thin)*si*co, e=wide*si*si+thin*co*co;
// The symmetric pen matrix has unit determinant.
const fmt=n=>Number(n.toFixed(4));
const penMatrix=[a,b,b,e,0,0].map(fmt).join(' ');
const inverseMatrix=[e,-b,-b,a,0,0].map(fmt).join(' ');
const d=continuousPath(passages,start,finish).split('\n').map(command=>{
  const [op,...coords]=command.split(/\s+/);
  const points=[];
  for(let i=0;i<coords.length;i+=2){
    const x=Number(coords[i]), y=Number(coords[i+1]);
    points.push(fmt(e*x-b*y),fmt(a*y-b*x));
  }
  return op+' '+points.join(' ');
}).join('\n');
const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="${p.width}" height="${p.height}" viewBox="-181 78 1280 720">
<title>迟到的拥抱</title>
<desc>车站出站口的重逢。画纸上的线迹始于闸机，止于旅人的眼睑。</desc>
<defs>
  <radialGradient id="ink" gradientUnits="userSpaceOnUse" cx="615" cy="284" r="536" gradientTransform="matrix(${inverseMatrix}) translate(615 284) scale(0.85 1.25) translate(-615 -284)">
    <stop offset="0" stop-color="${p.ink}"/>
    <stop offset="0.43" stop-color="${p.ink}"/>
    <stop offset="0.76" stop-color="${p.edgeInk}"/>
    <stop offset="1" stop-color="${p.distantInk}"/>
  </radialGradient>
</defs>
<rect x="-181" y="78" width="1280" height="720" fill="${p.paper}"/>
<path id="continuous-ink" transform="matrix(${penMatrix})" data-start="${start}" data-end="${finish}" d="${d}" fill="none" stroke="url(#ink)" stroke-width="${p.lineWidth}" stroke-linecap="round" stroke-linejoin="round"/>
</svg>\n`;
// Keep the original directory-based npm command as well as named PNG output.
const namedOutput = process.argv[2] === '--output';
if (namedOutput && !process.argv[3]) throw new Error('Missing PNG file name');
const out = namedOutput ? dir : path.resolve(process.argv[2] ?? dir);
const pngPath = namedOutput ? path.resolve(process.argv[3]) : path.join(out, 'final.png');
const svgPath = path.join(out, 'final.svg');
if (pngPath === svgPath) throw new Error('Choose a separate PNG file name');
const png = new Resvg(svg).render().asPng();
fs.mkdirSync(out, {recursive: true});
fs.mkdirSync(path.dirname(pngPath), {recursive: true});
fs.writeFileSync(svgPath, svg);
fs.writeFileSync(pngPath, png);
