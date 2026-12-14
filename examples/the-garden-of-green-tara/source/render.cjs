// The substrate is applied after opaque color and contour, in final pixel coordinates.
const fs = require('fs');
const path = require('path');
const {Resvg} = require('@resvg/resvg-js');
const {PNG} = require('pngjs');
const root=__dirname;
const par=JSON.parse(fs.readFileSync(path.join(root,'parameters.json'),'utf8'));
const vector=path.join(root,'painting.svg');
const raster=new Resvg(fs.readFileSync(vector)).render();
const {pixels,width,height}=raster;
const out=new PNG({width,height,colorType:2,inputColorType:6});
let r=par.surfaceSeed>>>0;
function random(){r ^= r<<13;r ^= r>>>17;r ^= r<<5;return (r>>>0)/4294967296;}
function field(step) {
  const cols=Math.ceil(width/step)+2,rows=Math.ceil(height/step)+2;
  const grid=Float32Array.from({length:cols*rows},()=>random()*2-1);
  return (x,y)=>{
    const i=Math.floor(x/step),j=Math.floor(y/step),idx=j*cols+i;
    let tx=x/step-i,ty=y/step-j;tx=tx*tx*(3-2*tx);ty=ty*ty*(3-2*ty);
    const up=grid[idx]+tx*(grid[idx+1]-grid[idx]),dn=grid[idx+cols]+tx*(grid[idx+cols+1]-grid[idx+cols]);
    return up+ty*(dn-up);
  };
}
const broad=field(74),bloom=field(19),tooth=field(3.7);
const warp=Array.from({length:width},(_,i)=>Math.sin(i*1.827+Math.sin(i*.133)*.51)*1.3+(random()-.5)*1.9);
const weft=Array.from({length:height},(_,i)=>Math.sin(i*2.14+Math.sin(i*.18)*.4)*1.15+(random()-.5)*2.0);
for(let y=0;y<height;y++)for(let x=0;x<width;x++){
  const idx=4*(y*width+x),a=broad(x,y),b=bloom(x,y),g=tooth(x,y);
  const weave=warp[x]*(.6+.4*Math.sin(y*.83))+weft[y]*(.72+.28*Math.cos(x*.77));
  const granule=(random()-.5)*7.7+g*3.7;
  const tint=par.clothStrength*(a*4.4+b*3.7+weave+granule);
  for(let c=0;c<3;c++)out.data[idx+c]=Math.max(0,Math.min(255,Math.round(pixels[idx+c]+tint*(c===2?.86:1)+(c===0?b*1.2*(par.clothStrength/0.78):0))));
  out.data[idx+3]=255;
}
const target=process.argv.slice(2).find(arg=>arg!=='--from-svg')||'rendered.png';
fs.writeFileSync(target,PNG.sync.write(out,{colorType:2,inputColorType:6,deflateLevel:9}));
