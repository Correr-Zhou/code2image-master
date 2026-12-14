// Rasterize native grayscale stencils and lay each transparent ink on the paper.
import {existsSync,readFileSync,writeFileSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {Resvg} from '@resvg/resvg-js';
import {PNG} from 'pngjs';
import {drawSeparations} from './compose.mjs';
import {fontPath} from './font-assets.cjs';
const root=dirname(fileURLToPath(import.meta.url));
const load=name=>readFileSync(join(root,name),'utf8');
const recipe=JSON.parse(load('parameters.json'));
const {paper,vermilion,indigo}=recipe;
const {width,height,seed,grain,indigoOffset}=recipe.print;
if (width*9!==height*16) throw Error('Use a 16:9 sheet.');
function plate(svg,offset) {
  if(offset){
    // Paper feed registration moves the complete blue separation.
    svg=svg.replace('</defs>',`</defs><g transform="translate(${offset.join(' ')})">`).replace('</svg>','</g></svg>');
  }
  return new Resvg(svg,{background:'white',fitTo:{mode:'width',value:width},
    font:{loadSystemFonts:false,fontFiles:[fontPath('DejaVuSans.ttf')]}}).render().pixels;
}
let generated;
const separations=['garden.svg','visitors.svg'].map((name,i)=>{
  if (existsSync(join(root,name))) return load(name);
  generated ??= drawSeparations(recipe);
  return generated[i];
});
const red=plate(separations[0]),blue=plate(separations[1],indigoOffset);
const img=new PNG({width,height});
let state=seed>>>0;
function random(){state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296;}
const printGrain=process.argv.includes('--flat')?0:grain;
const redAbs=vermilion.map((v,c)=>1-v/paper[c]);
const blueAbs=indigo.map((v,c)=>1-v/paper[c]);
for(let i=0;i<img.data.length;i+=4){
  const fiber=random()-.5,feed=random(),inkA=random(),inkB=random();
  // Sparse pinholes and lighter ink deposition share some of the stock's tooth.
  const tooth=Math.max(0,fiber)*.045+(feed<.011?.23:0);
  const redLift=printGrain*(tooth+.056*inkA+(inkA<.019?.27:0));
  const blueLift=printGrain*(tooth+.035*inkB+(inkB<.016?.24:0));
  const a=(1-red[i]/255)*(1-redLift), b=(1-blue[i]/255)*(1-blueLift);
  for(let c=0;c<3;c++){
    const stock=paper[c]+fiber*3.2*printGrain;
    img.data[i+c]=Math.round(stock*(1-redAbs[c]*a)*(1-blueAbs[c]*b));
  }
  img.data[i+3]=255;
}
writeFileSync(process.argv[2]||'night-garden.png',PNG.sync.write(img,{colorType:2,deflateLevel:9}));
