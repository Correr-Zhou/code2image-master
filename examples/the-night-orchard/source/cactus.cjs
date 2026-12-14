const {f,pt,shape,line,ellipse,circle,group,mix,add,smooth,pointsPath,curve,atFrame,offset,rand}=require('./geometry.cjs');
const mainCurve=[[-35,400],[104,492],[430,568],[655,468],[802,403],[813,286],[966,272]];
function arm(points,width,start,end,c,seed,pale=false) {
 const random=rand(seed);
 const n=pale?10:19;
 const notches=Array.from({length:n},(_,i)=>(i+.45+random()*.29)/n);
 function surf(t,u){
  const frame=atFrame(points,t),s=width(t);
  let cut=0;
  for(const p of notches){
   const d=(t-p)*n;
   if(Math.abs(d)<.47)cut+=Math.exp(-d*d*46)*(.13+.035*Math.sin(p*22));
  }
  const contour=s*(1-cut*Math.abs(u))*(1+(.06*Math.sin(t*17))*(1+u));
  return offset(frame,u*contour);
 }
 const section=(a,b,u,n=195)=>Array.from({length:n+1},(_,i)=>{
  const t=a+(b-a)*i/n;return surf(t,typeof u==='function'?u(t):u)
 });
 const silhouette=section(start,end,-1).concat(section(end,start,1));
 let s=shape(pointsPath(silhouette,true),pale?'#839780':c.sage,c.ink,2.45);
 const spine=t=>.12+.19*Math.sin(t*6-.6);
 s+=shape(pointsPath(section(start,end,spine).concat(section(end,start,1)),true),pale?'#597c70':'#516f65');
 s+=shape(pointsPath(section(start,end,-.66).concat(section(end,start,-.78)),true),'#b2bc90');
 s+=line(pointsPath(section(start,end,spine)),'#414f50',1.4);
 s+=line(pointsPath(section(start,end,t=>spine(t)-.1)),'#c5c496',1);
 // Areoles are embedded at the shallow marginal indentations, in short groups.
 for(const t of notches){
  if(t<start+.012||t>end-.018)continue;
  for(const side of [-1,1]){
   const fr=atFrame(points,t),p=surf(t,side*.9),tilt=Math.atan2(fr.ty,fr.tx)*180/Math.PI;
   s+=ellipse(...p,2.25,1.3,tilt,'#665e54');
   for(let j=0;j<3;j++){
    const a=(j-1)*.63+(random()-.5)*.2,len=1.6+random()*3;
    s+=line('M'+pt(p)+'l'+pt([(fr.nx*side*Math.cos(a)+fr.tx*Math.sin(a))*len,(fr.ny*side*Math.cos(a)+fr.ty*Math.sin(a))*len]),'#d0bc8d',.66);
   }
  }
 }
 // Dashed cut lines follow the skin between the nodes.
 for(let i=0;i<(pale?90:190);i++){
  const t=start+.02+random()*(end-start-.06),u=-.44+random()*1.26;
  s+=line(pointsPath(section(t,t+.004+random()*.02,u,5)),u>.35?'#3e645d':'#98aa89',.61,'opacity=".82"');
 }
 return s;
}
function fruit(c,seed){
 const random=rand(seed);
 let s=shape('M-8 -6C-23 3 -36 21 -34 42C-33 62 -19 80 0 87C17 79 33 64 35 43C38 23 24 2 9 -5Z','#b86e67',c.ink,2.1);
 s+=shape('M-10 -1C-34 22 -27 58 -7 76C-29 66 -39 44 -32 23Q-24 3 -10 -1Z','#885d61');
 s+=shape('M0 1C13 7 26 27 24 51Q25 66 14 74C40 53 40 23 18 3Z','#d59079');
 // Overlapping triangular scales curl away from the ripe skin.
 const scales=[
 [-25,20,-39,-2,10],[-30,42,-45,20,11],[-25,62,-40,47,12],
 [24,18,36,-7,9],[32,42,47,21,11],[22,65,38,45,11],
 [-8,28,-18,3,10],[12,41,19,10,10],[-9,58,-19,38,9],[7,74,15,55,7],[0,88,-11,79,6]
 ];
 for(const [x,y,tx,ty,w] of scales) {
  const dx=tx-x,dy=ty-y;
  s+=shape('M'+pt([x-w,y-3])+'Q'+pt([x+dx*.6,y+dy*.35])+' '+pt([tx,ty])+'Q'+pt([tx+5,ty+Math.abs(dy)*.7])+' '+pt([x+w,y-3])+'Q'+pt([x+2,y+7])+' '+pt([x-w,y-3])+'Z','#cb8b74','#835f59',1.05);
  s+=shape('M'+pt([x-1,y])+'Q'+pt([x+dx*.55,y+dy*.4])+' '+pt([tx,ty])+'Q'+pt([tx+4,ty+9])+' '+pt([x+4,y-6])+'Z','#a8aa78');
 }
 for(let i=0;i<80;i++){
  const x=(random()-.5)*58,y=10+random()*61;
  if((x/30)**2+((y-40)/40)**2<.8) s+=circle(x,y,.35+random()*.36,'#e5aa8a');
 }
 return s;
}
function drawing(config){
 const c=config.colors,main=curve(mainCurve,config.flowerLoad,370);
 const fork=atFrame(main,.535).pos;
 const side=curve([fork,add(fork,[84,-45]),[801,445],[866,482],[965,544],[1083,565],[1170,474]],7,250);
 const branch=arm(side,t=>1.25+24*Math.pow(Math.sin(t*Math.PI),.77)+7*(1-t),0,1,c,85,true);
 const node=offset(atFrame(side,.75),16),shoulder=add(node,[1,21]);
 // The fruit narrows into the pedicel. The arm's uninterrupted lower edge
 // covers the far end of the neck, so its suspension survives reduction.
 let under=group(fruit(c,config.seed),'translate('+pt(shoulder)+') rotate(-12) scale(.92)');
 const pedicel=shape('M-5 -3C-7 7 -6 13 -11 23C-5 19 -2 18 0 17C5 17 10 20 15 25C11 12 6 9 7 -3Z','#879077','#615a52',1.35)+
  shape('M-2 0Q0 11 -3 18Q1 15 3 14L4 -1Z','#c0a681')+
  line('M-2 0Q0 8 -1 13','#d0b592',.72);
 under+=group(pedicel,'translate('+pt(node)+')')+branch;
 let top=arm(main,t=>config.stemWidth*(1-.7*t)+1.5,0,.695,c,config.seed);
 // A wide imbricated hypanthium grows from the shallow terminal notch.
 // Its outside edge is continuous beneath the distinct scales.
 const base=.597,tip=.983;
 const tubeWidth=t=>{
   const u=(t-base)/(tip-base);
   return 22*Math.pow(Math.sin(Math.PI*u/2),.65);
 };
 const surface=(t,u)=>offset(atFrame(main,t),u*tubeWidth(t));
 const strip=(a,b,u)=>Array.from({length:91},(_,i)=>surface(a+(b-a)*i/90,u));
 top+=shape(pointsPath(strip(base,tip,-1).concat(strip(tip,base,1)),true),'#ac9c73','#414b48',2.1);
 top+=shape(pointsPath(strip(base,tip,.15).concat(strip(tip,base,1)),true),'#8e7966');
 top+=line(pointsPath(strip(base,tip,-.57)),'#d5bf88',1.6);
 top+=line(pointsPath(strip(base,tip,-.36)),'#c3ba8b',.89);
 // Widening scales overlap from the cactus end toward the receptacle,
 // with swept points continuing the gesture of the sepals.
 const stations=[
  [.651,-1,21,10,'#a99d72'],[.67,1,29,12,'#a7a178'],
  [.704,-1,24,15,'#c1a27c'],[.738,1,30,17,'#bba17d'],
  [.784,-1,29,19,'#c7ab7a'],[.81,1,27,13,'#b78e77'],
  [.858,-1,28,19,'#ceaa78'],[.904,1,25,16,'#bc9378']];
 for(const [t,sideSign,len,lift,pigment] of stations){
   const fr=atFrame(main,t),w=tubeWidth(t),root=offset(fr,sideSign*w*.37,8),end=offset(fr,sideSign*(w+lift),-len);
   const dx=end[0]-root[0],dy=end[1]-root[1],ll=Math.hypot(dx,dy),norm=[-dy/ll,dx/ll];
   function blade(u,edge){
     const breadth=6.7*Math.sin(Math.PI*Math.pow(u,.68))*(1-u*.48);
     const bend=sideSign*4.1*Math.sin(u*Math.PI);
     return add(mix(root,end,u),norm,bend+edge*breadth);
   }
   const ribs=(u,v,edge)=>Array.from({length:18},(_,i)=>blade(u+(v-u)*i/17,edge));
   top+=shape(pointsPath(ribs(0,1,-1).concat(ribs(1,0,1)),true),pigment,'#6c6756',1.21);
   top+=shape(pointsPath(ribs(.1,.92,-.85).concat(ribs(.92,.1,-.14)),true),'#cfc695');
   top+=line(pointsPath(ribs(.12,.9,.12)),'#8c846b',.73);
 }
 // Two close-fitting green calyx scales seat the young tube on the areole.
 const basal=atFrame(main,.629),v=(n,t)=>pt(offset(basal,n,t));
 top+=shape('M'+v(-9,-20)+'Q'+v(-9,3)+' '+v(-15,14)+'Q'+v(-6,14)+' '+v(3,-5)+'Q'+v(0,-14)+' '+v(-9,-20)+'Z','#8c9d7b','#52665a',1.1);
 top+=line('M'+v(-9,-19)+'Q'+v(-4,-4)+' '+v(-13,13),'#b5b793',1.1);
 return {main,under,top};
}
module.exports={drawing,mainCurve};
