const fs = require('node:fs');
const { fontFiles } = require('./font-assets.cjs');
const { Resvg } = require('@resvg/resvg-js');
const cfg = require('./parameters.json');
const p = cfg.palette;
const escape = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const num = n => +n.toFixed(3);
const ss = cfg.stations.map((s,i) => {
  const time = idx => cfg.firstHour + idx*cfg.intervalHours;
  const peak = Math.max(...s.stage);
  const when = time(s.stage.indexOf(peak));
  let spans = [];
  for (let j=1;j<s.stage.length;j++) {
    const a = s.stage[j-1], b = s.stage[j];
    if (a <= s.alert && b <= s.alert) continue;
    const cross = a === b ? 0 : (s.alert-a)/(b-a);
    const start = time(a > s.alert ? j-1 : j-1+cross);
    const end = time(b > s.alert ? j : j-1+cross);
    if (spans.length && Math.abs(start-spans.at(-1)[1])<1e-9) spans.at(-1)[1]=end;
    else spans.push([start,end]);
  }
  return {...s, time, peak, when, spans, duration:spans.reduce((a,[l,r])=>a+r-l,0),
    color:i?p.downstream:p.upstream, tint:i?p.downstreamTint:p.upstreamTint, diamond:i===1};
});
const first = cfg.firstHour, last = ss[0].time(ss[0].stage.length-1), lag = ss[1].when-ss[0].when;
function clock(h) {
  const m=Math.round(h*60);
  return String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');
}
function elapsed(h) {
  const m=Math.round(h*60); return Math.floor(m/60)+' h '+String(m%60).padStart(2,'0')+' min';
}
const dline = points => points.map(([x,y],i)=>(i?'L':'M')+num(x)+' '+num(y)).join(' ');
const drawPath=(d,stroke='none',sw=1,fill='none',extra='')=>'<path d="'+d+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+sw+'" stroke-linecap="round" stroke-linejoin="round" '+extra+'/>';
const line=(x1,y1,x2,y2,color,w=1,extra='')=>drawPath(dline([[x1,y1],[x2,y2]]),color,w,'none',extra);
const rect=(x,y,w,h,fill,extra='')=>'<rect x="'+num(x)+'" y="'+num(y)+'" width="'+num(w)+'" height="'+num(h)+'" fill="'+fill+'" '+extra+'/>';
const circle=(x,y,r,fill,stroke='none',sw=0)=>'<circle cx="'+num(x)+'" cy="'+num(y)+'" r="'+r+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+sw+'"/>';
function txt(x,y,value,size,opts={}) {
  const {fill=p.ink,weight=400,spacing=0,anchor='start',mono=false}=opts;
  return '<text x="'+num(x)+'" y="'+num(y)+'" text-anchor="'+anchor+'" fill="'+fill+'" font-family="Liberation '+(mono?'Mono':'Sans')+'" font-weight="'+weight+'" font-size="'+size+'" letter-spacing="'+spacing+'">'+escape(value)+'</text>';
}
const cap=(x,y,v,o={})=>txt(x,y,v,11.2,{fill:p.muted,mono:true,spacing:1.1,...o});
const group=(id,content,extra='')=>'<g id="'+id+'" '+extra+'>'+content+'</g>';
function mark(s,x,y,r,fill=p.paper,stroke=s.color,sw=1.8) {
  return s.diamond ? drawPath(dline([[x,y-r*1.16],[x+r*1.16,y],[x,y+r*1.16],[x-r*1.16,y]])+'Z',stroke,sw,fill) : circle(x,y,r,fill,stroke,sw);
}
function svg(body) {
  return '<svg xmlns="http://www.w3.org/2000/svg" width="'+cfg.canvas.width+'" height="'+cfg.canvas.height+'" viewBox="0 0 1280 720"><title>'+escape(cfg.title)+'</title>'+body+'</svg>';
}
function render(body,out,width=cfg.canvas.width,svgOut) {
  const doc=svg(body);
  if(svgOut) fs.writeFileSync(svgOut,doc);
  const image=new Resvg(doc,{fitTo:{mode:'width',value:width},font:{loadSystemFonts:false,fontFiles:fontFiles('fonts')}});
  fs.writeFileSync(out,image.render().asPng());
}
module.exports={cfg,p,ss,first,last,lag,clock,elapsed,num,dline,drawPath,line,rect,circle,txt,cap,group,mark,render};
