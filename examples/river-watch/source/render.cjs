const path = require('node:path');
const {
  cfg, p, ss, first, last, lag, clock, elapsed, dline, drawPath, line,
  rect, txt, cap, group, mark, render
} = require('./graphics.cjs');
const { layout:g, x, y, points, capPolygons } = require('./layout.cjs');
const { riverHeader } = require('./river.cjs');
const edge = 1280-g.margin;
const muted=p.muted;
const hours=ss[0].stage.map((_,j)=>ss[0].time(j));

function masthead() {
  let content = rect(0,0,1280,g.headerHeight,p.ink)+riverHeader(508,480,g.headerHeight);
  content += rect(g.margin,14,137,22,p.highlight);
  content += txt(g.margin+68.5,29.4,cfg.designation,11.8,{mono:true,spacing:1.2,anchor:'middle'});
  content += txt(g.margin-3,94,cfg.title,67.5,{weight:700,fill:p.paper,spacing:-3});
  content += txt(edge,48,cfg.date,29,{weight:700,fill:p.paper,anchor:'end',spacing:-.65});
  content += txt(edge,76,clock(first)+'–'+clock(last)+' local',14.7,{mono:true,fill:p.lightInk,anchor:'end'});
  return group('masthead',content);
}

function grid() {
  let content='';
  for(let v=g.minimumStage;v<=3.5;v+=0.5) {
    content+=line(x(first),y(v),x(last),y(v),v===g.minimumStage?'#93A8A0':p.grid,v===g.minimumStage?1.1:.8);
    content+=txt(x(first)-15,y(v)+4.2,v.toFixed(1),12.4,{fill:muted,mono:true,anchor:'end'});
  }
  for(const hour of hours) {
    content+=line(x(hour),g.plotBottom,x(hour),g.plotBottom+4,'#93A8A0',.9);
    content+=txt(x(hour),g.plotBottom+21,clock(hour),12.3,{mono:true,fill:muted,anchor:'middle'});
  }
  return group('stage-and-time-axes',content);
}

function aboveAlertCap(station) {
  const id=station.diamond?'downstream-cap-hatch':'upstream-cap-hatch';
  const hatching='<defs><pattern id="'+id+'" patternUnits="userSpaceOnUse" width="6" height="6"><path d="M-2 2L2 -2M0 6L6 0M4 8L8 4" stroke="'+station.color+'" stroke-opacity=".30" stroke-width=".8"/></pattern></defs>';
  const caps=capPolygons(station).map(poly=>{
    const d=dline(poly)+'Z';
    return drawPath(d,'none',0,station.tint)+drawPath(d,'none',0,'url(#'+id+')');
  }).join('');
  return group(id+'-region',hatching+caps);
}

function threshold(s) {
  const height=y(s.alert),elbow=height+(s.diamond?10:-10);
  let content=line(x(first),height,x(last),height,s.color,1.1,'stroke-dasharray="5.5 4"');
  content+=drawPath(dline([[x(last),height],[x(last)+5,height],[x(last)+15,elbow],[x(last)+20,elbow]]),s.color,1);
  content+=txt(x(last)+27,elbow+4.2,s.name+' alert',13.4,{fill:s.color,weight:700});
  content+=txt(edge,elbow+4.2,s.alert.toFixed(2)+' m',14.1,{fill:s.color,anchor:'end',mono:true});
  return group(s.name.toLowerCase()+'-alert-line',content);
}

function hydrograph(s) {
  let content=drawPath(dline(points(s)),s.color,3.5);
  for(const [px,py] of points(s))content+=mark(s,px,py,3.25,p.paper,s.color,1.8);
  content+=mark(s,x(s.when),y(s.peak),5.3,s.color,p.paper,1.2);
  return group(s.name.toLowerCase()+'-stage',content);
}

function crestDimension() {
  const [up,down]=ss, left=x(up.when),right=x(down.when),mid=(left+right)/2,yy=g.lagY;
  let content='';
  for(const s of ss) {
    content+=line(x(s.when),yy+8,x(s.when),y(s.peak)-8,'#9BAEA4',1,'stroke-dasharray="2 3.8"');
  }
  content+=line(left,yy,right,yy,p.ink,1.1)+line(left,yy-5,left,yy+5,p.ink,1.3);
  content+=drawPath(dline([[right-5,yy-4],[right,yy],[right-5,yy+4]]),p.ink,1.4);
  content+=rect(mid-63,yy-14,126,27,p.paper);
  content+=txt(mid,yy+6,lag+' h crest lag',20,{weight:700,spacing:-.3,anchor:'middle'});
  return group('observed-crest-interval',content);
}

function crestLabel(s) {
  const side=s.diamond?1:-1,xx=x(s.when)+side*12, yy=y(s.peak)-14;
  const a=s.diamond?'start':'end';
  // The two lines share an outer edge. Paper behind the label interrupts grid rules.
  const boxLeft=s.diamond?xx-3:xx-159;
  let content=rect(boxLeft,yy-42,162,44,p.paper);
  content+=txt(xx,yy-29,s.name.toUpperCase(),12.2,{fill:s.color,weight:700,spacing:1.45,anchor:a});
  content+=txt(xx,yy-2,s.peak.toFixed(2)+' m',27,{fill:s.color,weight:700,spacing:-.75,anchor:a});
  content+=txt(xx+side*95,yy-3,clock(s.when),16.9,{fill:s.color,mono:true,anchor:a});
  return group(s.name.toLowerCase()+'-crest-label',content);
}

function mainChart() {
  let content=txt(g.margin,165,'River stage',33,{weight:700,spacing:-1.1});
  content+=txt(g.margin,187,'Hourly readings (m)',14,{fill:muted});
  content+=grid()+ss.map(aboveAlertCap).join('')+ss.map(threshold).join('')+crestDimension();
  content+=ss.map(hydrograph).join('')+ss.map(crestLabel).join('');
  return group('river-stage-comparison',content);
}

function durationRow(s,index) {
  const yy=g.durationRows[index];
  let content=mark(s,g.margin+4.5,yy,3.3,s.color,s.color,1.3);
  content+=txt(g.margin+12,yy+5,s.name,14.2,{weight:700});
  content+=rect(x(first),yy-5,x(last)-x(first),10,'#E0E6DD');
  for(const h of hours)content+=line(x(h),yy-5,x(h),yy+5,'#BAC8BE',.75);
  for(const [a,b] of s.spans){
    const left=x(a),right=x(b);
    content+=rect(left,yy-10,right-left,20,s.color);
    content+=txt((left+right)/2,yy+4.6,clock(a)+'–'+clock(b),13.5,{mono:true,fill:'#FFFFFF',anchor:'middle'});
  }
  content+=txt(x(last)+36,yy+6.3,'≈ '+elapsed(s.duration),20,{weight:700,spacing:-.4,fill:s.color});
  return group(s.name.toLowerCase()+'-exceedance-window',content);
}

function alerts() {
  let content=line(g.margin,g.durationRule,edge,g.durationRule,p.ink,1);
  content+=txt(g.margin,509,'Time above alert',23.5,{weight:700,spacing:-.6});
  content+=txt(edge,506,'Crossing times estimated by linear interpolation between hourly readings.',13.4,{fill:muted,anchor:'end'});
  return group('time-above-alert',content+ss.map(durationRow).join(''));
}

function observationLog() {
  const paper='#E8EDE5', logRight=x(last)+36;
  const halfCell=(x(last)-x(first))/(hours.length-1)*.43;
  let content=rect(0,g.logTop,1280,720-g.logTop,paper)+line(g.margin,g.logTop,edge,g.logTop,p.ink,1);
  content+=txt(g.margin,630,'Hourly log',19.5,{weight:700,spacing:-.5});
  content+=txt(g.margin+101,629,'Stage (m)',13.3,{fill:muted});
  for(const h of hours)content+=txt(x(h),648,clock(h),11.6,{mono:true,fill:muted,anchor:'middle'});
  content+=cap(logRight,648,'ALERT LINE',{spacing:1});
  for(const [i,s] of ss.entries()) {
    const yy=g.logRows[i];
    content+=txt(g.margin,yy,s.name,13.5,{weight:700,fill:s.color});
    for(const [j,value] of s.stage.entries()){
      const px=x(s.time(j));
      if(value>s.alert)content+=rect(px-halfCell,yy-14,halfCell*2,19,s.tint);
      content+=txt(px,yy,value.toFixed(2),14.5,{mono:true,fill:value>s.alert?s.color:p.ink,anchor:'middle'});
    }
    content+=txt(logRight,yy,s.alert.toFixed(2)+' m',14.5,{mono:true,fill:s.color});
  }
  content+=line(logRight-15,638,logRight-15,700,'#BDCCC1',.8);
  return group('hourly-readings',content);
}

const body = rect(0,0,1280,720,p.paper)+masthead()+mainChart()+alerts()+observationLog();
const args=process.argv.slice(2);
const out=path.resolve(args[0] || 'final.png');
render(body,out,cfg.canvas.width,args[1]?path.resolve(args[1]):undefined);
