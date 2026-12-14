const {s,P,Ln,arr,tx,S,M,I,group,pathD,circle,tip,dashed,model}=require('./native'),g=require('./geometry');
const p=s.paper,r=s.reverse,h=s.shadow,ink=s.ink,col=s.accent;
const edge=(a,b,c,d,w=1)=>Ln(a,b,c,d,ink,w);
const fold=(a,b,c,d)=>Ln(a,b,c,d,col,1.25,dashed);
const prior=(pts)=>P(pts,'none',s.rule,.8).replace('stroke-linejoin','stroke-dasharray="2.5 2.5" stroke-linejoin');
const turn=(x,y)=>group(x,y,1,arr(-10,5,-8,-10,5,-6,4.6)+arr(10,-4,9,9,-4,7,4.6));
function diamond(x,y,k,second=false){const w=34,t=-34,b=34;return group(x,y,k,P([[0,t],[w,0],[0,b],[-w,0]],p)+P([[-w,0],[0,b],[0,-3]],r,ink,.75)+P([[w,0],[0,b],[0,-3]],second?r:p,ink,.75)+(second?P([[0,t],[-6,t+8],[0,-2]],h,ink,.7):''))}
function hat(k=1){return group(0,0,k,P([[-58,24],[0,-34],[58,24]],p)+P([[-58,24],[0,-34],[0,24]],r,ink,.8)+P([[-58,24],[-47,12],[47,12],[58,24]],p)+edge(0,-34,0,12,.8))}
function simpleTri(x,y,k){return group(x,y,k,P([[-44,21],[0,-23],[44,21]],p)+P([[0,-23],[-44,21],[4,21]],r,ink,.8))}
function action(i,mode='space',cam=s.camera,detail=false){
 let o='';const direct=mode==='direct',z=detail?1.1:.95;
 if(i===1){
 const H=70,W=H/s.sheetRatio;
 o=P([[-W/2,-H/2],[W/2,-H/2],[W/2,H/2],[-W/2,H/2]],p)+fold(-W/2,0,W/2,0)+arr(0,-29,38,0,0,28,6);
 }else if(i===2){
 o=P([[-44,-30],[44,-30],[44,31],[-44,31]],r)+P([[-44,-31],[44,-31],[44,29],[-44,29]],p)+fold(0,-30,0,29)+arr(31,-6,5,-23,-29,-4,5)+pathD('M-27 1 Q0 -11 24 2',col,1.1,'none',dashed)+tip(24,2,22,4.5);
 }else if(i===3){
 const w=44,tot=w*s.sheetRatio,top=-31,base=top+w,bt=top+tot;
 o=prior([[-w,top],[w,top],[w,base],[-w,base]])+P([[-w,base],[0,top],[w,base],[w,bt],[-w,bt]],p)+P([[-w,base],[0,top],[0,base]],r)+P([[0,top],[w,base],[0,base]],r)+arr(-39,top+2,-31,top+22,-6,base-5,5)+arr(39,top+2,31,top+22,6,base-5,5);
 }else if(i===4){
 o=group(-26,3,.69,hat()+fold(-58,24,58,24)+arr(-12,38,8,28,3,14,6))+turn(23,0)+group(56,5,.42,P([[-58,24],[0,-34],[58,24]],p)+P([[-58,24],[-45,9],[45,9],[58,24]],r,ink,1.6));
 }else if(i===5||i===7){
 const k=i===5?1:.85;
 if(direct){
 o=group(-35,0,k,P([[-37,0],[0,-16],[36,0],[0,24]],h)+P([[-37,0],[0,-15],[-5,8],[0,24]],r)+P([[36,0],[0,-15],[-5,8]],p,ink,.7));
 }else{
 const a=model(g.pocket(.54,-85),cam,-35,0,39*k,'pocket',detail);
 o=a.out;
 }
 o+=arr(-73,-16,-63,-13,-57,-6,5)+arr(-1,-18,-5,-12,-11,-8,5)+Ln(6,4,16,4,s.muted,.8)+tip(16,4,0,3.8,s.muted)+diamond(47,2,.77*k,i===7);
 }else if(i===6){
 o=diamond(-24,0,1)+fold(-56,0,8,0)+arr(-20,28,0,0,-20,-28,5)+turn(25,0)+simpleTri(59,7,.45);
 }else if(i===8){
 o=P([[-36,-8],[-9,-31],[0,-18],[10,-32],[37,-10],[0,32]],p)+P([[-36,-8],[-9,-31],[-2,-1],[0,32]],r)+P([[10,-32],[37,-10],[0,32],[4,0]],r)+P([[-9,-31],[0,-22],[10,-32],[3,-1],[-2,-1]],h,ink,.8);
 o+=circle(-9,-30,2.3,col)+circle(10,-31,2.3,col)+arr(-12,-30,-32,-33,-55,-20,6)+arr(13,-31,33,-34,56,-21,6);
 }
 return o;
}
function directBoat(x,y,k){
const f=P([[-87,-23],[0,-9],[87,-30],[49,12],[-53,19]],h)+P([[-44,5],[-4,-50],[33,-1]],p)+P([[-4,-50],[8,-2],[33,-1]],r)+P([[-87,-23],[0,-1],[87,-30],[49,12],[-53,19]],p)+Ln(0,-1,4,16,ink,.7);
return group(x,y,k,f);
}
module.exports={action,diamond,hat,simpleTri,directBoat};
