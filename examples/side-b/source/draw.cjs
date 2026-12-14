'use strict';
// All coordinates are in half-resolution design units (1280 × 720).
// A shared pivot keeps the separate time impressions registered.
const glyphs = {
  S: {
    advance: 102,
    d: 'M 101,0 L 98,27 H 46 C 37,27 33,29 33,34 C 33,39 37,41 46,41 H 59 C 87,41 102,50 102,69 C 102,90 87,101 60,101 H 0 L 3,74 H 56 C 66,74 70,72 70,67 C 70,63 66,61 57,61 H 43 C 14,61 0,51 0,32 C 0,12 16,0 41,0 Z'
  },
  I: { advance: 32, d: 'M0 0 H32 V101 H0 V43 L17 28 V25 L0 40 V35 L17 20 V17 L0 32 V27 L17 12 V9 L0 24Z' },
  D: {
    advance: 105,
    d: 'M0,0 H47 C82,0 104,18 104,50 C104,82 82,101 47,101 H0Z M33,27 V74 H44 C61,74 71,65 71,50 C71,36 61,27 45,27 Z'
  },
  E: { advance: 88, d: 'M0,0 H89 V27 H33 V39 H79 L77,62 H33 V74 H89 V101 H0Z' },
  B: {
    advance: 102,
    d: 'M0,0 H56 C82,0 96,9 96,26 C96,37 90,45 77,49 C94,52 102,60 102,73 C102,91 86,101 58,101 H0Z M34,22 V41 H51 C59,41 64,38 64,32 C64,25 59,22 51,22Z M34,61 V79 H56 C64,79 69,76 69,70 C69,64 64,61 56,61Z'
  }
};
function esc(value) {
  return String(value).replaceAll('&', '&amp;').replaceAll('"', '&quot;').replaceAll('<', '&lt;');
}
function attrs(obj) {
  return Object.entries(obj).filter(([,value]) => value !== undefined)
    .map(([key,value]) => ` ${key}="${esc(value)}"`).join('');
}
const tag = (name, values, child) => child === undefined
  ? `<${name}${attrs(values)}/>` : `<${name}${attrs(values)}>\n${child}\n</${name}>`;
const group = (id, child, transform) => tag('g', { id, transform }, child);
const path = (d, fill, more = {}) => tag('path', { d, fill, ...more });
const line = (d, color, w, more = {}) => path(d, 'none', { stroke:color, 'stroke-width':w, ...more });
const circle = (cx,cy,r,fill,more = {}) => tag('circle', {cx,cy,r,fill,...more});
const rect = (x,y,width,height,fill) => tag('rect', {x,y,width,height,fill});
const oval = (cx,cy,rx,ry,fill,more = {}) => tag('ellipse', {cx,cy,rx,ry,fill,...more});
const ring = (r,c,w) => circle(0,0,r,'none', {stroke:c, 'stroke-width':w});
const translate = ([x,y]) => `translate(${x} ${y})`;
function label(text,x,y,size,spacing,fill,anchor='start') {
  return tag('text', {x,y,fill, 'text-anchor':anchor,'font-family':'DejaVu Sans','font-size':size,'letter-spacing':spacing}, esc(text));
}
function letters(text, x, y, sx, sy, spacing, fill) {
  let pen=0;
  const marks = Array.from(text, ch => {
    const g = glyphs[ch];
    if (!g) throw Error(`No drawn glyph for ${ch}`);
    const mark = path(g.d, fill, { transform: `translate(${pen} 0)`, 'fill-rule':'evenodd' });
    pen += g.advance + spacing;
    return mark;
  });
  return tag('g', {'aria-label':text,transform:`translate(${x} ${y}) scale(${sx} ${sy})`},marks.join('\n'));
}
function arc(r,a,b) {
  const point = t => [Math.cos(t*Math.PI/180)*r,Math.sin(t*Math.PI/180)*r].map(n=>n.toFixed(3)).join(' ');
  return `M${point(a)} A${r} ${r} 0 ${b-a>180 ? 1 : 0} 1 ${point(b)}`;
}
function definitions(params) {
  const c=params.palette, s=params.printing.checkerSize;
  const pattern=tag('pattern', {id:'return-check',patternUnits:'userSpaceOnUse',width:2*s,height:2*s,patternTransform:'rotate(-3)'},
    rect(0,0,2*s,2*s,c.coral)+rect(0,0,s,s,c.ink)+rect(s,s,s,s,c.ink));
  return tag('defs',{}, pattern+tag('clipPath',{id:'return-boundary'},oval(0,-187,48,187,'#fff')));
}
function fan(params, detail) {
  const c=params.palette, f=params.impressions;
  const style={stroke:c.echo,'stroke-width':params.printing.echoWidth};
  const layers=f.echoes.map(({angle,widthRadius:rx,heightRadius:ry},i) =>
    group('previous-impression-'+(i+1),
      oval(0,-ry,rx,ry,'none',style) +
      oval(0,-ry,rx*0.365,ry*0.365,'none', {...style,'stroke-width':2.2}),
      `rotate(${angle})`));
  layers.push(group('edge-on',oval(0,-190,5.8,190,c.ink), `rotate(${f.edgeAngle})`));
  let reverse=oval(0,-187,48,187,c.coral) + oval(0,-187,17.5,68,c.cream);
  if (detail) reverse += tag('g',{'clip-path':'url(#return-boundary)'},
    path('M-65,-94 L65,-153 V-98 L-65,-39Z','url(#return-check)'));
  layers.push(group('opening-impression',reverse,`rotate(${f.returnAngle})`));
  return group('impressions',layers.join('\n'),translate(f.pivot));
}
function trackBands(c,detail) {
  const bands = [
    {tone:c.grooveCool,start:-168,end:-67, tracks:[129,134,140,146,167,173,180,196,202,209]},
    {tone:c.grooveWarm,start:32,end:130,tracks:[135,142,148,165,172,179,198,204]}
  ];
  let tracks='';
  for (const b of bands) {
    b.tracks.forEach((r,i) => {
      const a = b.start + (detail ? Math.floor(i/3)*1.9 : 0);
      const z = b.end + (detail ? (i%3===0 ? -4.5 : 0)+Math.floor(i/3)*2.5 : 0);
      tracks+=line(arc(r,a,z),b.tone,i%4===0 ? 1.85 : 1.1);
    });
  }
  return group('cut-grooves',tracks);
}
function record(params,detail) {
  const c=params.palette, rec=params.record;
  const side = params.text.title.split(' ')[1];
  const labelSize=rec.labelRadius;
  let face=circle(0,0,223,c.ink);
  if (detail) face+=ring(216.7,'#475052',0.85) + ring(105,'#576967',0.95);
  face += trackBands(c,detail);
  let stock=circle(0,0,89,c.lemon) +
    path('M-79.903 39.2 A89 89 0 0 1 39.2 -79.903Z', c.mint);
  stock += letters(side,-43,-47.3,.86,.936,0,c.ink);
  stock += circle(0,0,4.1,c.cream);
  face+=group('label',stock,`scale(${labelSize/89})`);
  return group('new-side',face,`${translate(rec.center)} scale(${rec.radius/223})`);
}
function signal(params) {
  // A short pickup, a longer accented beat, a rest, and a final double.
  const d='M 80,36 L 104,-1 L 119,21 L 157,-37 L 181,-4 L 218,-61 H 237 L 262,-100 L 275,-79 L 319,-141';
  return group('new-rhythm',line(d,params.palette.coral,params.printing.signalWidth,{'stroke-linejoin':'miter'}),
    `${translate(params.record.center)} scale(${params.record.radius/223})`);
}
function makePoster(params, detail=true) {
  const c=params.palette, t=params.title;
  const titleWord=params.text.title.split(' ')[0];
  let header=label(params.text.event,48,76,22.5,2.1,c.ink)
    +label(params.text.time,1226,76,22.5,1.3,c.ink,'end');
  let art=definitions(params)+rect(0,0,1280,720,c.paper)
    +group('event-information',header)
    +fan(params,detail)+record(params,detail)+signal(params)
    +group('title',letters(titleWord,t.x,t.y,t.scaleX,t.scaleY,t.spacing,c.ink));
  return '<?xml version="1.0" encoding="UTF-8"?>\n'+tag('svg',{
    xmlns:'http://www.w3.org/2000/svg',width:params.canvas.width,height:params.canvas.height,
    viewBox:'0 0 1280 720',role:'img','aria-label':params.text.title
  },art)+'\n';
}
module.exports = {makePoster};
