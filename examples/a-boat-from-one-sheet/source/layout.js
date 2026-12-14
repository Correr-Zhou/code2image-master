const {s,tx,S,M,I,pathD}=require('./native');
const mono=(x,y,t,size=9,c=s.muted)=>tx(x,y,t,size,c,M);
const serif=(x,y,t,size=20,c=s.ink,opts='')=>tx(x,y,t,size,c,I,opts);
function sea(x,y,w,h,deep,detail=false){
 let o='',seed=357;
 const rng=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/4294967296};
 for(let row=0;row<(detail?25:13);row++){
 const yy=y+row*4.7; const margin=12+Math.abs(row-4)*4;
 for(let xx=x+margin;xx<x+w-margin;){
 const len=(9+rng()*45)*(1-row/60),amp=.3+rng()*1.25;
 const stop=Math.min(xx+len,x+w-margin);
 o+=pathD('M'+xx+' '+yy+' q'+((stop-xx)*.27)+' '+(-amp)+' '+((stop-xx)*.54)+' 0 t'+((stop-xx)*.46)+' 0',deep?'#8aafac':s.rule,.52,'none','opacity="'+(.79-row*.014)+'"');
 xx=stop+3+rng()*15;
 }
 }
 return o;
}
module.exports={mono,serif,sea};
