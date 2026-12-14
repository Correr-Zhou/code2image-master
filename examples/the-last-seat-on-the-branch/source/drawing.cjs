// Small native SVG vocabulary. All coordinates in the picture are expressed in spread units (960 × 540).
const fs = require('node:fs');
const {Resvg} = require('@resvg/resvg-js');

function number(n){return Number(n.toFixed(4))}
function path(d, fill, attrs=''){return '<path d="'+d+'" fill="'+fill+'" '+attrs+'/>'}
function circle(x,y,r,fill){return '<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+fill+'"/>'}
function line(d,color,width,attrs=''){
 return '<path d="'+d+'" fill="none" stroke="'+color+'" stroke-width="'+width+'" stroke-linecap="round" stroke-linejoin="round" '+attrs+'/>';
}
function group(content,attrs){return '<g '+attrs+'>'+content+'</g>'}
function transform(content,t){return group(content,'transform="'+t+'"')}
function pointList(points){return points.map(p=>p.map(number).join(' ')).join(' L')}
function lens(x,y,angle,length,width,color){
 return transform(path('M0 0 Q'+number(length*.4)+' '+number(-width)+' '+length+' 0 Q'+number(length*.52)+' '+width+' 0 0Z',color),'translate('+x+' '+y+') rotate('+angle+')');
}
function random(seed) {
 return ()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
}
function document(content,defs,w=2560,h=1440){
 return '<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="0 0 960 540"><defs>'+defs+'</defs>'+content+'</svg>';
}
function render(svg,where,width){
 fs.writeFileSync(where,new Resvg(svg,width?{fitTo:{mode:'width',value:width}}:{}).render().asPng());
}
module.exports={number,path,circle,line,group,transform,pointList,lens,random,document,render};
