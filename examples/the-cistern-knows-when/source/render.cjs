const fs=require('fs'),path=require('path');
const {P,svg,render,rect,text,line,poly,ell,pathD,tag,group,cam,scene,rad}=require('./draw.cjs');
const target=process.argv[2]||'final.png',construction=process.argv.includes('--construction'),detail=construction?1:2;
const camera=cam(P.camera.azimuth,P.camera.elevation);
function panel(x,open){
 const sc=scene(camera,open,detail),k=1.25,tx=x+15,ty=603, p=camera.p;
 const project=q=>p(q).map((v,i)=>v*k+(i?ty:tx));
 const guide=(str,x0,y0,dest,side='middle')=>{
  let q=project(dest),w=side==='start'?4:0;
  return line([[x0+w,y0+4],[x0+w,y0+10],q],P.muted,.95)+ell(...q,1.75,1.75,P.ink)+text(x0,y0,str,15.5,{color:P.ink,anchor:side});
 };
 let out=text(x,211,open?'Open':'Closed',43,{bold:true});
 out+=text(x+1,240,open?'Low float · water enters':'Raised float · flow stops',19.5,{color:P.muted});
 out+=tag('g',{transform:'translate('+tx+' '+ty+') scale('+k+')'},sc.s);
 let labels='';
 if(open){
  labels+=guide('Seal',x+59,264,sc.arm(-71,-11.5,6))+guide('Pivot',x+194,301,sc.arm(0,3,6))+guide('Linkage',x+299,335,sc.arm(89,2,4))+guide('Float',x+448,415,sc.arm(195,29,9));
  const from=project([sc.inletX,68,2]);labels+=text(x+41,570,'Inlet',15.5,{bold:true})+line([[x+74,565],[x+82,565],from],P.muted,.9)+ell(...from,1.7,1.7,P.ink);
 }else{
  labels+=guide('Seal seats',x+75,264,sc.arm(-71,-11.5,6))+guide('Float',x+450,273,sc.arm(190,29,10));
  const pt=project([245,sc.waterY,36]);labels+=text(x+274,460,'Water level',15.5)+line([[x+280,443],[x+280,431],pt],P.muted,.95)+ell(...pt,1.7,1.7,P.ink);
 }
 return group(open?'open-state':'closed-state',out+group((open?'low':'high')+'-annotations',labels));
}
let s=rect(0,0,1280,720,P.paper)+group('heading',text(54,90,P.title,69,{serif:true})+text(58,131,'A rising float turns a lever and seals the water inlet.',22,{color:P.muted})+line([[57,157],[1221,157]],P.rule,1));
s+=panel(59,true)+panel(678,false);
function arrow(x,y,w){return line([[x,y],[x+w,y],[x+w-5,y-4]],P.muted,1.5)+line([[x+w,y],[x+w-5,y+4]],P.muted,1.5);}
s+=group('causal-sequence',line([[57,642],[1221,642]],P.rule,1)+text(58,685,'Water level rises',23,{bold:true})+arrow(270,677,45)+text(357,685,'Float lifts',23,{bold:true})+arrow(496,677,45)+text(583,685,'Lever turns',23,{bold:true})+arrow(755,677,45)+text(844,685,'Seal closes the inlet',23,{bold:true}));
const orig=svg(1280,720,s).replace('width="1280" height="720"','width="2560" height="1440"');
fs.writeFileSync(path.join(path.dirname(target),path.basename(target,'.png')+'.svg'),orig);
render(orig,target,2560);
