const fs=require('node:fs');
const {fontPath}=require('./font-assets.cjs');
const {Resvg}=require('@resvg/resvg-js');
const {PNG}=require('pngjs');
const {svg}=require('./plate.cjs');
const cfg=require('./parameters.json');
const output=process.argv[2]||'final.png', vector=process.argv[3];
const artwork=svg(cfg);
if(vector)fs.writeFileSync(vector,artwork);
const raster=new Resvg(artwork,{font:{loadSystemFonts:false,fontFiles:[fontPath('fonts/DejaVuSans.ttf')]}}).render();
const img=PNG.sync.read(raster.asPng());
// Deterministic fine paper tooth. The underlying vector separations and
// all the engraving on the plant are untouched by this single print effect.
let state=cfg.seed>>>0;
function noise(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296}
const k=cfg.paperGrain;
for(let i=0;i<img.data.length;i+=4) {
 const r=noise(),m=noise();
 const d=((r+m-1)*13+(r>.993?11:0)-(m>.993?10:0))*k;
 img.data[i]=Math.max(0,Math.min(255,Math.round(img.data[i]+d)));
 img.data[i+1]=Math.max(0,Math.min(255,Math.round(img.data[i+1]+d*.90)));
 img.data[i+2]=Math.max(0,Math.min(255,Math.round(img.data[i+2]+d*.78)));
}
fs.writeFileSync(output,PNG.sync.write(img,{colorType:2,deflateLevel:9}));
