const fs=require('node:fs');
const {rect,path,line,group,svg,render}=require('./vector.cjs');
const {lettering}=require('./letters.cjs');
const {elevation}=require('./elevation.cjs');
const {chart}=require('./sky.cjs');
const params=require('./parameters.json');

function inscriptions(c,type){
  let frame=path('M44 626V490H204V495H405V500H875V495H1076V490H1236V626Z',c.stock,`stroke="${c.ink}" stroke-width="1.8"`);
  frame+=line(44,632,1236,632,c.ink,1);
  const title=lettering(type.title,640,type.titleTop,type.titleHeight,c.ink,{
    face:'display',align:'middle',width:type.titleWidth,tracking:type.titleTracking
  });
  const venue=lettering(type.institution,68,662,17.7,c.ink,{tracking:type.footerTracking,weight:8.3});
  const date=lettering(type.event,1212,663,16.5,c.ink,{align:'end',tracking:type.footerTracking,weight:8});
  return group(frame,'inscription-stone')+group(title,'title')+group(venue+date,'event-details');
}
function draw({colors,sky,inscriptions:type}){
  return svg(rect(0,0,1280,720,colors.stock)+chart(colors,sky)+elevation(colors)+inscriptions(colors,type));
}
if(require.main===module){
  const output=process.argv[2]||'final.png';
  const artwork=draw(params);
  if(process.argv[3])fs.writeFileSync(process.argv[3],artwork);
  render(artwork,output,2560);
}
module.exports={draw};
