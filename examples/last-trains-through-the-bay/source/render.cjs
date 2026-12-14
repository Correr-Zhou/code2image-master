'use strict';
const fs = require('node:fs');
const path = require('node:path');
const {Resvg} = require('@resvg/resvg-js');
const {fontFiles} = require('./font-assets.cjs');
const data = require('./network.json');
const shore = require('./shore.cjs');
const output = path.resolve(process.argv[2] || 'output.png');
const W = data.canvas.width;
const H = data.canvas.height;
const C = data.palette;
const stations = data.stations;
const lines = data.lines;

function escapeXml(s) {
  return String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;');
}
function tag(name, attrs, contents = '') {
  const attributes = Object.entries(attrs).map(([k,v])=> k+'="'+escapeXml(v)+'"').join(' ');
  return '<'+name+' '+attributes+'>'+contents+'</'+name+'>';
}
const group = (id,contents)=>tag('g',{id},contents);
const rect = (x,y,width,height,fill,other={})=>tag('rect',{x,y,width,height,fill,...other});
const circle = (cx,cy,r,fill,stroke='none',sw=0)=>tag('circle',{cx,cy,r,fill,stroke,'stroke-width':sw});
const inkPath = (d,fill,stroke='none',sw=0,other={})=>tag('path',{
  d,fill,stroke,'stroke-width':sw,'stroke-linejoin':'round','stroke-linecap':'round',...other
});
const rule = (x1,y1,x2,y2,color,sw=1)=>inkPath('M'+x1+' '+y1+' L'+x2+' '+y2,'none',color,sw);
const bold={'font-weight':700}, mono={'font-family':'Liberation Mono'};
const italic={'font-family':'Liberation Serif','font-style':'italic'};
const center={'text-anchor':'middle'}, right={'text-anchor':'end'};
function text(x,y,words,size,fill=C.ink,extra={}) {
  return tag('text',{x,y,'font-family':'Liberation Sans','font-size':size,fill,...extra},escapeXml(words));
}
function overline(x,y,words,size=12,extra={}) {
  return text(x,y,words.toUpperCase(),size,C.muted,{...bold,'letter-spacing':1.55,...extra});
}
const stationLines = Object.fromEntries(Object.keys(stations).map(id =>
  [id,lines.filter(line=>line.stops.includes(id))]
));
const terminals = new Set(lines.flatMap(line=>[line.stops[0],line.stops.at(-1)]));
const crossing = new Set(data.sharedCrossing.stops);
function port(id, code){
  const [x,y]=stations[id].at;
  return [x,y+(crossing.has(id)&&code===data.sharedCrossing.parallelLine?data.sharedCrossing.portOffset:0)];
}
function servicePath(line) {
  if (line.legs.length!==line.stops.length-1) throw Error('Invalid legs: '+line.code);
  let d='M'+port(line.stops[0],line.code).join(' ');
  line.legs.forEach((controls, index)=>{
    const [x,y]=port(line.stops[index+1],line.code);
    const command=controls.match(/[LHVQ](?=[^LHVQ]*$)/)[0];
    d+=' '+controls+' '+(command==='H'?x:command==='V'?y:x+' '+y);
  });
  return inkPath(d,'none',line.color,line.strokeWidth,{id:'line-'+line.code});
}
function badge(x,y,line,w=25,size=15) {
  return rect(x-w/2,y-w/2,w,w,line.color,{rx:w*.16})+
    text(x,y+.342*size,line.code,size,C.paper,{...bold,...center});
}
function transfer(x,y,radius=10){
  return circle(x,y,radius,C.paper,C.ink,3)+circle(x,y,3,C.ink);
}
function lock(x,y){
  const off=data.sharedCrossing.portOffset;
  return rect(x-9,y-9,18,18+off,C.paper,{stroke:C.ink,'stroke-width':3,rx:9})+
    circle(x,y,3,C.ink)+circle(x,y+off,3,C.ink);
}
function stops() {
  const glyphs=[], labels=[];
  for (const [id,station] of Object.entries(stations)) {
    const [x,y]=station.at, [dx,dy,anchor]=station.label;
    const memberships=stationLines[id], service=memberships[0];
    const interchange=memberships.length>1, terminus=terminals.has(id);
    const symbol=crossing.has(id)?lock(x,y):interchange?transfer(x,y):
      terminus?badge(x,y,service):circle(x,y,5.4,C.paper,service.color,3);
    glyphs.push(group('stop-'+id,symbol));
    labels.push(text(x+dx,y+dy,station.name,interchange?18.5:17.5,C.label,{
      id:'name-'+id,'text-anchor':anchor,...(interchange||terminus?bold:{})
    }));
  }
  return group('station-symbols',glyphs.join(''))+group('station-labels',labels.join(''));
}
function lockNote() {
  const [leftId,rightId]=data.sharedCrossing.stops;
  const [x,y]=stations[leftId].at, [x2]=stations[rightId].at;
  const mid=(x+x2)/2;
  return inkPath('M'+x+' '+(y+44)+' v8 H'+x2+' v-8','none',C.muted,1.2)+
    text(mid,y+79,stationLines[leftId].map(line=>line.code).join(' + ')+'  /  LOCK SPAN',13,C.ink,{...center,...mono,'letter-spacing':0.5})+
    text(mid,y+100,'Both lines stop at each lock.',16,C.ink,center);
}
function places(){
  return overline(55,198,data.shores.west,16)+overline(1545,198,data.shores.east,16,right)+
    text(797,583,data.shores.bay[0],28,C.muted,{...italic,...center})+
    text(797,606,data.shores.bay[1],23,C.muted,{...italic,...center});
}
function title(){
  const h=data.masthead;
  const mark=group('municipal-rail-mark',
    rect(55,49,58,62,C.ink,{rx:4})+
    inkPath('M64 64 H73 L81 72 H100 M64 80 H100 M77 96 H84 L100 80','none',C.paper,4.5)+
    rect(87,67,5,18,C.ink,{rx:2.5,stroke:C.paper,'stroke-width':1.8})
  );
  const keys=lines.map((line,i)=>{
    const x=618+(i%2)*198,y=67+Math.floor(i/2)*38;
    return badge(x,y,line,23,15)+text(x+21,y+6,line.name,18,C.ink,bold);
  }).join('');
  const nightPanel=rect(1218,0,382,151,C.ink)+
    inkPath('M1281 49 A12 12 0 1 0 1296 65 A15 15 0 0 1 1281 49 Z',C.paper)+
    text(1310,66,h.scheduleTitle.toUpperCase(),14,C.paper,{...bold,'letter-spacing':1.6})+
    text(1274,105,h.timeWindow,29,C.paper,mono)+
    text(1276,131,h.serviceNote,15,'#C5D2CD');
  return mark+overline(132,54,h.agency,15)+
    text(127,119,h.title,72,C.ink,{...bold,'letter-spacing':-3.1})+
    rule(573,48,573,114,C.line)+keys+nightPanel+rule(55,151,1545,151,C.ink,1.5);
}
function guide(){
  const journey=data.journey;
  const title=stations[journey.origin].name+' to '+stations[journey.legs.at(-1).to].name;
  let current=journey.origin;
  const legs=journey.legs.map((leg,i)=>{
    const line=lines.find(l=>l.code===leg.line);
    if(!line.stops.includes(current)||!line.stops.includes(leg.to)) throw Error('Invalid sample journey');
    current=leg.to;
    const x=[391,600,818][i];
    const arrowOffset=i===1?164:145;
    const arrow=i===2?'':inkPath('M'+(x+arrowOffset)+' 837 h18 m-4 -4 4 4 -4 4','none',C.muted,1.3);
    return badge(x,837,line,25,16)+text(x+21,843,stations[leg.to].name,19,C.ink,bold)+
      overline(x+21,815,i===2?'Alight at':'Change at',11)+arrow;
  }).join('');
  const legend = circle(1060,813,5,C.paper,C.muted,2.5)+text(1076,818,'Station',17)+
    transfer(1203,813,8)+text(1219,818,'Transfer',17)+
    rect(1054,837,13,28,C.paper,{stroke:C.ink,'stroke-width':2.3,rx:6.5})+
    circle(1060.5,844,2.3,C.ink)+circle(1060.5,858,2.3,C.ink)+
    text(1076,857,'Transfer between parallel lines',17);
  return rule(55,762,1545,762,C.ink,1.5)+overline(55,803,'Cross-bay journey',13)+
    text(55,845,title,28,C.ink,bold)+legs+rule(1012,793,1012,864,C.line)+legend;
}
const body=group('geography',shore({tag,group,rect,inkPath,rule,text,C}))+
  group('masthead',title())+group('geographical-names',places())+
  group('services',lines.map(servicePath).join(''))+stops()+group('lock-span-note',lockNote())+group('passenger-guide',guide());
const svg=tag('svg',{xmlns:'http://www.w3.org/2000/svg',width:W,height:H,viewBox:data.canvas.viewBox.join(' ')},body);
const engine=new Resvg(svg,{font:{loadSystemFonts:false,fontFiles:fontFiles('fonts')}});
fs.writeFileSync(output,engine.render().asPng());
if (process.argv[3]) fs.writeFileSync(path.resolve(process.argv[3]),svg);
