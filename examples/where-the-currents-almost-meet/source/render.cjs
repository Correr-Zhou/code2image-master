const fs=require('node:fs');
const {Resvg}=require('@resvg/resvg-js');
const field=require('./field.json');
const {position}=require('./field.cjs');
const {hairline,filament}=require('./marks.cjs');

let seeds;
try {
  seeds = require('./seeds.json');
} catch (error) {
  if (error.code !== 'MODULE_NOT_FOUND') throw error;
  seeds = require('./plant.cjs');
}

const {sin,cos,abs,exp}=Math;
const output=process.argv[2]||'final.png';
const svgIndex=process.argv.indexOf('--svg');
const bounded=x=>Math.max(0,Math.min(1,x));

function mix(a,b,t){
  let result='#';
  for(const i of [1,3,5]){
    const u=parseInt(a.slice(i,i+2),16),v=parseInt(b.slice(i,i+2),16);
    result+=Math.round(u+(v-u)*bounded(t)).toString(16).padStart(2,'0');
  }
  return result;
}
function sample(seed){
  const {flux,startPotential:a,endPotential:b}=seed;
  // Short tapered particles still need enough points to articulate both ends.
  const n=Math.max(seed.kind==='silt'?7:13,Math.ceil(abs(b-a)/field.samplingStep));
  const pts=[];
  for(let j=0;j<=n;j++) pts.push(position(field,a+(b-a)*j/n,flux));
  return pts;
}
function visible(pts) {
  let left=true,right=true,above=true,below=true;
  for(const [x,y] of pts){
    if(x>=-2) left=false;
    if(x<=field.view[0]+2) right=false;
    if(y>=-2) above=false;
    if(y<=field.view[1]+2) below=false;
  }
  return !(left||right||above||below);
}
function colourOf(palette,value) {
  return value<=0.46?mix(palette.deep,palette.mid,value/0.46):mix(palette.mid,palette.bright,(value-0.46)/0.54);
}
function principalInk(seed,palette,defs){
  const i=seed.index,f=i/(field.seedPlacement.families-1);
  const v=0.12+0.37*seed.band+0.28*exp(-10*f)+(i%17===3?0.17:0);
  const id=(seed.side<0?'cool':'warm')+'-'+i;
  const stops=[];
  for(let step=0;step<=12;step++){
    const x=step/12;
    const focus=exp(-(((x-0.52)/0.245)**2)) * exp(-abs(seed.flux)*2.8);
    const slow=cos(x*6.1+i*0.123+sin(i*0.29)*0.37);
    const sheen=(0.5+0.5*cos(9*x+i*0.18))*seed.band;
    const amount=(v*(0.66+0.27*slow)+0.22*focus+0.20*sheen)*field.inkStrength;
    stops.push('<stop offset="'+x.toFixed(4)+'" stop-color="'+colourOf(palette,amount)+'"/>');
  }
  defs.push('<linearGradient id="'+id+'" gradientUnits="userSpaceOnUse" x1="0" x2="'+field.view[0]+'">'+stops.join('')+'</linearGradient>');
  return 'url(#'+id+')';
}

const colours=field.water;
const defs=['<linearGradient id="water" x2="1" y2=".4"><stop stop-color="'+colours[0]+'"/><stop offset=".51" stop-color="'+colours[1]+'"/><stop offset="1" stop-color="'+colours[2]+'"/></linearGradient>'];
const drawing=[];
for(const side of [-1,1]){
  const palette=field.currents[side<0?0:1];
  drawing.push('<g id="'+(side<0?'northern':'southern')+'">');
  for(const kind of ['exterior tracer','filament','seam','silt']){
    drawing.push('<g id="'+(side<0?'n-':'s-')+kind.replaceAll(' ','-')+'">');
    for(const seed of seeds){
      if(seed.kind!==kind||seed.side!==side) continue;
      const pts=sample(seed);
      if(!visible(pts)) continue;
      if(kind==='filament'){
        drawing.push(hairline(pts,principalInk(seed,palette,defs),seed.width));
      }else if(kind==='exterior tracer'){
        drawing.push(filament(pts,mix(colours[1],palette.mid,seed.strength),seed.width,true));
      }else if(kind==='seam'){
        drawing.push(filament(pts,mix(palette.deep,palette.bright,seed.strength*0.74),seed.width));
      }else if(field.suspendedMarks>0){
        const x=pts[Math.floor(pts.length/2)][0]/field.view[0];
        const gate=exp(-(((x-0.52)/0.36)**2))*exp(-abs(seed.flux)*0.8);
        const strength=(0.27+0.52*gate)*seed.strength*field.suspendedMarks;
        const ink=mix(palette.deep,palette.flash,strength);
        drawing.push(filament(pts,ink,seed.width));
      }
    }
    drawing.push('</g>');
  }
  drawing.push('</g>');
}
const [w,h]=field.canvas;
const svg='<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="0 0 '+field.view.join(' ')+'"><defs>'+defs.join('')+'</defs><rect width="100%" height="100%" fill="url(#water)"/>'+drawing.join('\n')+'</svg>';
if(svgIndex!==-1) fs.writeFileSync(process.argv[svgIndex+1],svg);
fs.writeFileSync(output,new Resvg(svg).render().asPng());
