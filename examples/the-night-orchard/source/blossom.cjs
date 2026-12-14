// Dragon-fruit corolla. Each row supplies the tip, half width, two
// signed bends and the colour index of an individual floral segment.
const {f,pt,shape,line,ellipse,circle,group,add,mix,cubic,smooth,rand}=require('./geometry.cjs');
const outer=[
 [-197,-29,10,7,-19,2],[-180,-83,13,-24,8,0],[-145,-139,12,6,26,1],
 [-109,-176,13,-12,-22,3],[-63,-196,11,19,8,0],[-15,-186,11,-16,20,1],
 [30,-203,12,8,-21,3],[79,-182,12,17,14,2],[131,-151,14,-23,19,1],
 [158,-117,12,4,-25,0],[190,-87,11,19,-11,2],[207,-35,14,-18,4,1],
 [191,13,15,6,17,3],[170,60,14,-8,19,0],[111,101,12,10,-25,1],
 [38,109,11,5,14,2],[-66,104,13,-12,-17,0],[-118,81,12,4,17,3],[-176,28,12,17,25,1]
];
const mid=[
 [-158,-24,25,-2,-18,1],[-151,-88,24,-15,2,3],[-105,-133,29,10,19,1],
 [-58,-160,27,-9,18,3],[4,-158,31,18,-10,0],[62,-153,31,5,19,2],
 [108,-124,25,18,12,3],[146,-82,29,-12,-4,0],[154,-26,26,15,-13,1],
 [144,29,20,4,-15,2],[102,63,23,-7,12,1],[-108,67,21,-13,7,0],[-150,24,23,9,18,3]
];
const inner=[
 [-119,-47,25,-6,-16,1],[-85,-93,28,4,18,2],[-32,-119,31,13,4,0],
 [28,-116,32,-19,13,2],[79,-92,28,12,13,1],[108,-55,27,-2,-20,0],
 [119,-5,23,-7,13,3]
];
const lip=[
 [116,20,23,-16,8,1],[85,60,28,7,-15,0],[36,81,27,-2,22,3],
 [-18,85,27,13,-6,0],[-70,67,27,-7,13,2],[-108,38,24,-2,13,0],[-118,3,23,9,-9,3]
];
const outerInks=[
 ['#a46b56','#d2a16c','#785954','#c99572'],
 ['#c69565','#ddbe83','#926a52','#efc88c'],
 ['#8b8362','#baaf75','#686e5b','#ddd19a'],
 ['#bd7c65','#e4a784','#956153','#f1bf91']
];
const milkInks=[
 ['#efdec0','#fcf0d5','#cfb9a2','#ae877b'],
 ['#e4cdb4','#f5e7ca','#bca89b','#ab8676'],
 ['#f0dfb6','#fff0cd','#cfb898','#b39077'],
 ['#e7d7bd','#f9ecd2','#bcb3aa','#ab8a81']
];
// An interpolated ribbon with unequal edge widths describes each folded plane.
// Ink accents, fine veins and printed shadow all share that surface parameter.
function tepal(row,root,index,kind,seed){
 const [x,y,w,b1,b2,color]=row,dx=x-root[0],dy=y-root[1],l=Math.hypot(dx,dy),
       n=[-dy/l,dx/l],tip=[x,y],random=rand(seed+301*index+kind*13007);
 const a=add(mix(root,tip,.36),n,b1),b=add(mix(root,tip,.73),n,b2);
 const center=t=>cubic(root,a,b,tip,t);
 const phase=random()*6.28,skew=random()*.24-.12,edgeFold=random()>.50?1:-1;
 const pigment=(kind===0?outerInks:milkInks)[color];
 function surface(t,u){
  const p=center(t),p0=center(Math.max(0,t-.002)),p1=center(Math.min(1,t+.002)),vx=p1[0]-p0[0],vy=p1[1]-p0[1],len=Math.hypot(vx,vy);
  const profile=Math.pow(Math.max(0,Math.sin(Math.PI*Math.pow(t,kind?1.15:.94))),kind?.79:1.04);
  const wave=kind?1+.105*Math.sin(t*11+phase+u)*t+.06*Math.sin(t*23+phase)*t:1;
  const width=w*profile*(1+u*skew)*(u>0?wave:2-wave);
  const curl=kind?Math.sin(Math.PI*t)*Math.pow(t,2)*9*Math.sin(t*9+phase)*u*u:0;
  return [p[0]-vy/len*u*width+vx/len*curl,p[1]+vx/len*u*width+vy/len*curl];
 }
 const pathAlong=(t0,t1,uf,nodes=12)=>Array.from({length:nodes+1},(_,i)=>{const v=i/nodes,t=t0+(t1-t0)*v;return surface(t,typeof uf==='function'?uf(t,v):uf)});
 const contour=(l,r)=>smooth(l)+smooth(r).replace(/^M[^C]+/,'L'+pt(r[0]))+'Z';
 const left=pathAlong(0,1,-1),right=pathAlong(1,0,1);
 let s=shape(contour(left,right),pigment[0],'#463e44',kind?1.8:1.5);
 const edge=pathAlong(.018,.986,edgeFold*.98);
 const fold=pathAlong(.986,.018,(t)=>edgeFold*(.14+.33*Math.sin(t*4+phase)*Math.sin(t*Math.PI)));
 s+=shape(contour(edge,fold),pigment[2]);
 const h=pathAlong(.13,.965,-edgeFold*.84);
 const h2=pathAlong(.965,.13,(t,v)=>-edgeFold*(.83-.55*Math.sin(Math.PI*v)));
 s+=shape(contour(h,h2),pigment[1]);
 const k=kind?7:3;
 for(let j=0;j<k;j++){
   const u=-.79+j*1.56/(k-1),t0=.09+random()*.22,t1=.71+random()*.24;
   const wire=pathAlong(t0,t1,(t,v)=>u*(.6+.37*v)+edgeFold*.12*Math.sin(Math.PI*v));
   s+=line(smooth(wire),pigment[3],j===Math.floor(k/2)?.82:.49,`opacity="${kind?.79:.9}"`);
 }
 // Close the near fold with a short, heavier edge, leaving the tip fine.
 s+=line(smooth(pathAlong(.26,.84,edgeFold*.99)),kind?'#73606a':'#6b514e',kind?1.02:.85);
 if(kind){
  for(let j=0;j<12;j++){
   const t=.23+random()*.61,u=edgeFold*(.45+random()*.43),len=.012+random()*.043;
   s+=line(smooth(pathAlong(t,t+len,u,3)),pigment[3],.54,'opacity=".56"');
  }
 }
 return s;
}
function blossom(config){
 const seed=config.seed,c=config.colors,random=rand(seed+80);
 let body='';
 function row(rows,kind,base,ox,oy){
  return rows.map((r,i)=>{
   const len=Math.hypot(r[0],r[1]);
   return tepal(r,[ox+r[0]/len*base,oy+r[1]/len*base*.52],i,kind,seed+Math.round(base*19))
  }).join('');
 }
 body+=row(outer,0,14,1,24);
 body+=row(mid,1,26,2,17);
 body+=row(inner,2,29,4,12);
 // Deep oblique bowl. Stamens rise from the wall and surround the lobed stigma.
 body+=shape('M-48 10C-41 -7 -26 -22 1 -23C28 -27 52 -16 55 -3C48 17 28 32 2 35C-17 35 -40 23 -48 10Z','#c69a71','#58434a',2);
 body+=shape('M-41 10C-21 -20 32 -25 48 -6C27 -9 7 0 -5 18C-17 25 -30 21 -41 10Z','#987063');
 const filaments=[];
 for(let i=0;i<104;i++){
  const ang=i*2.399963+random()*.17,rad=Math.sqrt((i+.5)/104);
  const x=4+Math.cos(ang)*rad*48,y=-6+Math.sin(ang)*rad*19-.12*x;
  filaments.push([x,y,ang]);
 }
 filaments.sort((a,b)=>a[1]-b[1]);
 for(const [x,y,ang] of filaments){
  const h=5+random()*10,bx=x*.52-3,by=24+(y+10)*.29;
  body+=line('M'+pt([bx,by])+'Q'+pt([x-5,y+h])+' '+pt([x,y]),'#735d59',1.9);
  body+=line('M'+pt([bx+.65,by-.85])+'Q'+pt([x-4.4,y+h])+' '+pt([x+.55,y-.6]),'#e9c68a',1.12);
  body+=ellipse(x,y,2.65,1.38,ang*18-16,c.pollen,'stroke="#805c4d" stroke-width=".56"');
 }
 // The near wall of the receptacle joins the insertion points of the
 // foreshortened front tepals; its folded edge hides their tapered roots.
 body+=shape('M-48 10C-38 24 -21 28 0 29C24 30 42 17 53 1C54 25 33 42 9 45C-12 49 -39 36 -48 10Z','#d7c6a8','#8c766d',1.15);
 body+=row(lip,3,26,4,17);
 // Long persistent style, terminating in an irregular crown of stigma lobes.
 body+=shape('M-7 26C1 14 13 -1 20 -13Q23 -20 22 -28Q27 -28 28 -23C28 -12 18 11 0 26Q-4 30 -7 26Z','#ddd29b','#7c7660',1);
 for(let i=0;i<9;i++){
  const angle=-Math.PI+(i/8)*Math.PI*1.64,len=13+random()*7;
  const tip=[24+Math.cos(angle)*len,-24+Math.sin(angle)*len*.83],bend=[24+Math.cos(angle)*len*.43,-30+Math.sin(angle)*len*.51];
  body+=shape('M23 -22Q'+pt(bend)+' '+pt(tip)+'Q'+pt(add(tip,[1,-4]))+' '+pt(add(tip,[2,-1]))+'Q'+pt(add(bend,[4,0]))+' 26 -22Z','#ede3b9','#8b886c',.8);
 }
 return group(body,'rotate(-9)','corolla');
}
module.exports={blossom};
