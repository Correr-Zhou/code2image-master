// Regenerate the editable seed positions from field.json's planting parameters.
const fs = require('node:fs');
const path = require('node:path');
const params = require('./field.json').seedPlacement;
let state = params.randomSeed >>> 0;
function random() {
  state = (Math.imul(1664525, state) + 1013904223) >>> 0;
  return state / 4294967296;
}
const round = n => Number(n.toFixed(7));
const seeds = [];
for (const side of [-1, 1]) {
  let flux = params.minimumFlux;
  for (let i=0; i<params.families; i++) {
    const f = i/(params.families-1);
    const band = (1+Math.cos(0.37*i+0.33*Math.sin(i*0.14)))/2;
    const width = (0.65+0.64*band+0.34*random())*(1-0.22*f);
    const interval = params.spacing*(0.63+0.72*random()+0.63*(1-band))*(1+2.8*f);
    seeds.push({kind:'filament', side, index:i, flux:round(side*flux), startPotential:round(side*2.1), endPotential:round(-side*2.1), interval:round(interval), width:round(width), band:round(band)});
    flux += interval;
  }
}
for(const side of [-1,1]) {
  for(const mouth of [-1,1]) {
    for(let i=0;i<18;i++){
      const flux = 0.00010*Math.exp(i*0.265);
      const nearest = 0.65+0.62*random()+0.07*Math.sin(i*0.53);
      seeds.push({kind:'exterior tracer',side,index:i,flux:round(side*flux),startPotential:round(mouth*nearest),endPotential:mouth*2.1,width:round(0.24+0.48*random()),strength:round(0.09+0.25*random())});
    }
  }
}
// Partial neighbouring trajectories: tidal seams and individual suspended traces.
// Their positions are independent of the renderer and all survive in seeds.json.
for(const parent of seeds.filter(s=>s.kind==='filament')){
  const {side,index,flux,interval,band}=parent;
  for(let j=0;j<4;j++){
    const center=-1.95+3.9*random();
    const span=0.12+0.58*random()+0.27*band;
    const offset=0.16+0.67*random();
    seeds.push({kind:'seam',side,index,flux:round(flux+side*interval*offset),
      startPotential:round(center+side*span/2),endPotential:round(center-side*span/2),
      width:round(0.24+0.62*random()),strength:round(0.18+0.51*random())});
  }
  for(let j=0;j<20;j++){
    // Two longer lodes follow the principal bands. Other silt is dispersed
    // in enough open water to show the direction at the fringes.
    const narrow=Math.sin(index*0.087+index*index*0.00031);
    const center=j<11?side*(0.07+0.72*narrow)+(random()+random()-1)*0.76:-1.78+3.56*random();
    const speed=0.008+0.071*Math.pow(random(),2);
    const offset=0.05+0.87*random();
    const width=0.25+1.32*Math.pow(random(),1.45);
    seeds.push({kind:'silt',side,index,flux:round(flux+side*interval*offset),
      startPotential:round(center+side*speed/2),endPotential:round(center-side*speed/2),
      width:round(width),strength:round(0.31+0.61*random())});
  }
}
if (require.main === module) {
  fs.writeFileSync(path.join(__dirname,'seeds.json'),JSON.stringify(seeds,null,2)+'\n');
}
module.exports = seeds;
