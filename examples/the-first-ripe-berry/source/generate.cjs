// The First Ripe Berry — original procedural vector master.
const fs = require('node:fs');
const nodePath = require('node:path');
const config = JSON.parse(fs.readFileSync(nodePath.join(__dirname, 'parameters.json'), 'utf8'));
const detailed = true;
let seed=config.seed, defs=[], nodes=[], id=0;
const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const fmt=n=>+n.toFixed(2), pt=p=>p.map(fmt).join(' ');
const lerp=(p,q,t)=>[p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t];
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const pol=(p,r,a)=>[p[0]+r*Math.cos(a*Math.PI/180),p[1]+r*Math.sin(a*Math.PI/180)];
function bez(p,c,q,t){return lerp(lerp(p,c,t),lerp(c,q,t),t)}
function path(d,c,extra=''){nodes.push('<path d="'+d+'" fill="'+c+'" '+extra+'/>')}
function line(d,c,w){path(d,'none','stroke="'+c+'" stroke-width="'+fmt(w)+'" stroke-linecap="round" stroke-linejoin="round"')}
function oval(x,y,rx,ry,c){nodes.push('<ellipse cx="'+fmt(x)+'" cy="'+fmt(y)+'" rx="'+fmt(rx)+'" ry="'+fmt(ry)+'" fill="'+c+'"/>')}
function group(attr,fn){nodes.push('<g '+attr+'>');fn();nodes.push('</g>')}
function tr(x,y,a=0,s=1){return 'transform="translate('+x+' '+y+') rotate('+a+') scale('+s+')"'}
function grad(x,y,x2,y2,colors){
 let k='p'+(++id), stops=colors.map(([at,c])=>'<stop offset="'+at+'" stop-color="'+c+'"/>').join('');
 defs.push('<linearGradient id="'+k+'" gradientUnits="userSpaceOnUse" x1="'+fmt(x)+'" y1="'+fmt(y)+'" x2="'+fmt(x2)+'" y2="'+fmt(y2)+'">'+stops+'</linearGradient>');return 'url(#'+k+')';
}
const pigment = config.pigments;
function brush(p,c,q,w,fam,opts={}){
 const colors=Array.isArray(fam)?fam:pigment[fam];
 const left=[],right=[];
 const n=detailed?28:15;
 function geom(t){
  const a=lerp(p,c,t), b=lerp(c,q,t), dx=b[0]-a[0],dy=b[1]-a[1], mag=Math.hypot(dx,dy)||1;
  const width=w*Math.pow(Math.max(.000001,Math.sin(Math.PI*Math.pow(t,opts.bias||.59))),opts.pow||.72)*(1+(opts.tilt||0)*t);
  const mid=lerp(a,b,t);return [mid,[-dy/mag*width,dx/mag*width]];
 }
 for(let j=0;j<=n;j++){const u=(1-Math.cos(Math.PI*j/n))*.5;const [m,nv]=geom(u);left.push(plus(m,nv));right.push([m[0]-nv[0],m[1]-nv[1]])}
 const fill=grad(...p,...q,[[0,colors[2]],[.19,colors[2]],[.53,colors[1]],[1,colors[0]]]);
 path('M'+left.map(pt).join('L')+'L'+right.reverse().map(pt).join('L')+'Z',fill);
 if(detailed&&w>2.8){
  const t0=.08+rand()*.08, t1=.61+rand()*.2, k=.47+rand()*.2, lp=[];
  for(let i=0;i<13;i++){const [m,n]=geom(t0+(t1-t0)*i/12);lp.push([m[0]+k*n[0],m[1]+k*n[1]])}
  path('M'+lp.map(pt).join('L'),'none','stroke="'+colors[2]+'" opacity=".48" stroke-linecap="round" stroke-width="'+fmt(Math.max(.32,w*.115))+'"');
 }
}
function leaf(x,y,a,l,w,f='leaf'){
 group(tr(x,y,a),()=>{
   const end=[l,0];
   for(let side of [-1,1]){
    brush([1,side*.4],[l*.49,side*w*1.22],[l,side*.25],w*(side<0?.64:.56),f,{bias:.85});
    if(detailed){
     for(let j=1;j<=3;j++){
      const t=j/5.3;
      brush([l*t,side*(3.2*Math.sin(Math.PI*t))],[l*(t+.14),side*w*.72],[l*(t+.20),side*w*(.83-(t-.4)**2)],.85,'light');
     }
    }
   }
 });
}
function spray(x,y,a,l,wide=1,f='leaf'){
 group(tr(x,y,a),()=>{
  line('M0 0 Q'+fmt(l*.48)+' '+fmt(l*-.14)+' '+fmt(l)+' 0','#597343',1.45*wide);
  for(let i=0;i<4;i++){let t=.17+i*.18, yb=-l*.28*t*(1-t),sz=l*(.40-i*.051);
   leaf(l*t,yb,-44+i*2,sz,sz*.135*wide,f);leaf(l*(t+.087),yb+1,31+i*1.3,sz*.83,sz*.124*wide,i%2?'olive':f);}
  leaf(l*.86,-l*.03,4,l*.37,l*.056*wide,f);
 });
}
function blossomHead(x,y,r,angle,family,type){
 const name = ({151:'left-peony',84:'left-aster',840:'upper-gold-flower',816:'lower-peony',721:'lower-aster'})[x];
 group('id="'+name+'" '+tr(x,y,angle),()=>{
  const cool=x<200, ochre=family==='peach';
  const outer=ochre?[
   ['#a34e34','#d87939','#efad59'],['#bc5037','#e49143','#f6c573'],['#94473c','#cc6336','#eda156']]:
   cool?[['#9c3c50','#c95862','#ed8a82'],['#9e3a4e','#da676b','#f8ab90'],['#9e4551','#d55c59','#ed8271']]:
   [['#8d3150','#c75968','#e48885'],['#a74254','#d8696b','#f5a481'],['#a43e51','#c75863','#e5897c']];
  const inner=ochre?[['#b46635','#edaa50','#ffe0a0'],['#bf6636','#f1b25b','#f9da8d']]:
   [['#aa4c40','#ec8d62','#f7c58a'],['#b84d4a','#ed906c','#ffcd93']];
  if(type==='rosette'){
   for(let tier=0;tier<2;tier++){
    const n=tier?12:17, ext=r*(tier?.55:1);
    for(let i=0;i<n;i++){
     const t=i/n, a=t*360+(tier?14:0)+6*Math.sin(2.1*i);
     const p=pol([0,0],ext*(.83+.17*Math.cos(i*2.14)),a);
     const base=pol([0,0],ext*.08,a-5);
     brush(p,pol([0,0],ext*.52,a+24*(tier?-1:1)+6*Math.sin(i)),base,ext*(.079+.026*Math.sin(i*1.66)**2),tier?inner[i%2]:outer[i%3],{bias:.63});
     if(!tier&&i%2===0){const h=pol([0,0],ext*.91,a-5);brush(h,pol([0,0],ext*.60,a+5),pol([0,0],ext*.30,a+11),ext*.017,'cream');}
    }
   }
   oval(0,0,r*.141,r*.125,'#804a39');
   for(let k=0;k<19;k++){const a=k*137.5,rr=r*.12*Math.sqrt(k/19),p=pol([0,0],rr,a);oval(...p,r*.022,r*.027,k%3?'#edaf53':'#eed78b')}
   return;
  }
  const axis=ochre?-99:(cool?-92:-101),curl=ochre?19:32;
  for(let tier=0;tier<3;tier++){
   const n=(ochre?[17,13,9]:[13,11,7])[tier], rad=r*[1,.78,.49][tier];
   const base=[r*(Math.sin(x)*.035+tier*.012),r*(.38-.012*tier)];
   for(let i=0;i<n;i++){
    const t=i/(n-1),u=2*t-1,sw=(ochre?88:83)*(1-.11*tier),a=axis+u*sw+2.5*Math.sin(i*2.3);
    const length=rad*(.58+.47*Math.sin(Math.PI*(.025+.95*t)))*(1+.085*Math.sin(i*1.9+.7*tier)+.025*Math.cos(i*5));
    const q=[base[0]+u*r*.13,base[1]+.13*Math.cos(u*1.7)*r];
    const p=pol(base,length,a+(ochre?-1:1)*9*Math.sin(t*Math.PI*2));
    const c=pol(q,length*(.53+.06*Math.cos(i)),a-u*curl+6*Math.sin(t*Math.PI));
    const w=rad*((ochre?.053:.085)+.035*Math.sin(Math.PI*t))*(.8+.25*Math.sin(i*3.37+.5)**2);
    brush(p,c,q,w,tier===2?inner[i%2]:outer[(i+tier)%3],{bias:tier===0?.78:.63,pow:.70});
    if(i%2===0||tier===0){
     let p2=bez(p,c,q,.13),m=bez(p,c,q,.39),e=bez(p,c,q,.74);
     brush(p2,plus(m,[r*.018,0]),e,w*.16,tier===2?'cream':inner[i%2],{bias:.57});
    }
   }
  }
  // Visible grains and paired translucent stamens sit on the cupped front of the blossom.
  for(let i=0;i<11;i++){
   const t=i/10,u=t*2-1,p=[r*(u*.22-.02),r*(.42+.06*Math.cos(u*2))],
   e=[p[0]+r*(.11*u-.08),p[1]-r*(.16+.089*Math.sin(i*1.81)**2)],
   c=[p[0]+r*(.1*u+.015),p[1]-r*.07];
   line('M'+pt(p)+' Q'+pt(c)+' '+pt(e),'#b47446',.65);
   oval(...e,r*(.017+.003*(i%3)),r*.025,i%3?'#f6c86b':'#935540');
  }
  for(let sign of [-1,1]){
   brush([sign*r*.42,r*.34],[sign*r*.23,r*.56],[0,r*.48],r*.063,'pine',{bias:.73});
   brush([sign*r*.24,r*.45],[sign*r*.16,r*.58],[0,r*.49],r*.040,'olive');
  }
 });
}
function flower(x,y,rad,angle,family='pink',type='fan'){ blossomHead(x,y,rad,angle,family,type); }
function berry(x,y,r,ripe=false){
 const k='d'+(++id),cols=ripe?['#ff9e74',config.target,'#a21d39']:['#ffd68c','#e6a341','#ba6933'];
 defs.push('<radialGradient id="'+k+'" cx="35%" cy="29%" r="70%"><stop stop-color="'+cols[0]+'"/><stop offset=".63" stop-color="'+cols[1]+'"/><stop offset="1" stop-color="'+cols[2]+'"/></radialGradient>');
 oval(x,y,r,r*1.03,'url(#'+k+')');
 oval(x-r*.24,y-r*.32,r*.24,r*.11,ripe?'#ffd9ad':'#fce2a0');
 if(detailed){for(let i=0;i<5;i++){const p=pol([x+r*.19,y+r*.47],r*.11,90+i*72);oval(...p,r*.064,r*.054,ripe?'#832e3b':'#9f6532')}
  if(ripe){line('M'+pt([x-r*.71,y+r*.18])+' Q'+pt([x-r*.54,y+r*.62])+' '+pt([x-r*.20,y+r*.70]),'#e75a5d',.75);
  brush([x-.6,y-r*.94],[x+2,y-r*1.13],[x+2.4,y-r*1.29],1.2,'olive');}
 }
}
function fruitSprig(x,y,a,s=1){
 group(tr(x,y,a,s),()=>{
  const forms=[[-24,-25,4.6],[-14,-37,5.2],[-3,-42,5.1],[9,-39,4.9],[22,-31,4.5],[-16,-24,5.7],[-4,-28,5.7],[9,-25,5.3],[0,-15,5.7]];
  for(const [xx,yy,r] of forms)line('M0 0 Q'+fmt(xx*.25)+' '+fmt(yy*.59)+' '+xx+' '+yy,'#7e844d',1);
  for(const [xx,yy,r] of forms)berry(xx,yy,r);
 });
}
function cubic(p,c,d,q,t){return bez(lerp(p,c,t),lerp(c,d,t),lerp(d,q,t),t)}
function quill(p,c,d,q,w,index){
 const anch=t=>cubic(p,c,d,q,t);
 function at(t,ratio){const m=anch(t),u=anch(Math.max(0,t-.001)),v=anch(Math.min(1,t+.001)),nx=v[1]-u[1],ny=u[0]-v[0],h=Math.hypot(nx,ny)||1;
  const pressure=Math.pow(Math.max(0,Math.sin(Math.PI*t)),.67)*(.82+.26*t);
  return [m[0]+nx/h*w*pressure*ratio,m[1]+ny/h*w*pressure*ratio];
 }
 const outlines=[];for(let i=0;i<=40;i++)outlines.push(at(i/40,1));
 for(let i=40;i>=0;i--)outlines.push(at(i/40,-1));
 const colors=[['#104855','#286d75','#3b9692'],['#104b65','#177e8a','#58ad9b'],['#224e5e','#2c7e82','#68ac90']][index%3];
 path('M'+outlines.map(pt).join('L')+'Z',grad(...p,...q,[[0,colors[0]],[.59,colors[1]],[1,colors[2]]]));
 if(!detailed)return;
 let shaft=[];for(let i=0;i<29;i++)shaft.push(at(.11+i*.03,.09));
 line('M'+shaft.map(pt).join('L'),index%2?'#b9c995':'#b9d6a9',.72);
 for(let j=0;j<10;j++){
  let t=.17+j*.068;
  for(let side of [-1,1]){
   const base=at(t,side*.08), ctl=at(t+.055,side*.71), tip=at(t+.10,side*.87);
   brush(base,ctl,tip,(1.02+.75*Math.sin(Math.PI*t))*(index%2?1:.88),side===1?'aqua':'blue',{bias:.62});
  }
 }
}
function bird(x,y,scale,flip,version){
 group('id="bluebird" transform="translate('+x+' '+y+') scale('+(scale*flip)+' '+scale+')"',()=>{
  const tailForms=[
   [[-161,65],[-230,64],[-320,115],[-389,122],6.6],
   [[-159,66],[-251,74],[-326,140],[-378,138],8.7],
   [[-159,69],[-260,90],[-312,158],[-381,151],9.8],
   [[-162,73],[-242,104],[-311,173],[-367,160],9.7],
   [[-158,74],[-247,114],[-288,176],[-341,172],8.7],
   [[-146,77],[-218,102],[-266,171],[-314,171],7.5]];
  group('id="tail-feathers"', () => {
   tailForms.forEach(([p,c,d,q,w],i) => group('id="quill-'+(i+1)+'"', () => quill(p,c,d,q,w,i)));
  });
  for(const [xf,off] of [[-124,0],[-89,1]]){
   line('M'+(xf-8)+' 94 q-1 14 4 20 l4 '+(5+off),'#885236',3.15);
   line('M'+(xf-4)+' '+(116+off)+' Q'+(xf+1)+' '+(121+off)+' '+(xf+5)+' '+(119+off)+' q7 -3 10 2','#8f5137',2.1);
   line('M'+xf+' '+(119+off)+' q-5 0 -8 5 m13 -6 q6 -2 9 1','#895335',1.65);
   if(detailed)line('M'+(xf-7)+' 108 l3 -.6 m-2 4 l2 -.4','#c39352',.86);
  }
  const silhouette='M-225 77 C-207 67 -184 42 -146 25 C-110 9 -83 16 -59 8 C-42 1 -36 -15 -20 -23 C-4 -31 12 -25 19 -13 Q24 -7 23 0 Q26 13 16 25 C7 38 -14 43 -28 58 C-53 84 -83 108 -119 108 C-151 109 -183 91 -206 85 Q-222 81 -235 82Z';
  const bodyfill=grad(-19,-1,-116,107,[[0,'#15515e'],[.27,'#1c7174'],[.60,'#56a39a'],[.85,'#95b793'],[1,'#d5c891']]);
  path(silhouette,bodyfill);
  group('id="neck-and-breast-marks"', plumage);
  const wing='M-229 77 C-183 57 -147 18 -110 21 Q-87 20 -70 35 C-80 55 -104 75 -140 83 C-173 91 -210 78 -237 82 Q-235 79 -229 77Z';
  path(wing,grad(-91,25,-192,84,[[0,'#227277'],[.47,'#155568'],[1,'#183c53']]));
  const wingF=[[-82,34,-127,46,-184,60,6.5],[-84,40,-141,65,-200,69,6.7],[-92,48,-150,79,-213,76,6],[-101,56,-155,88,-222,81,4.6],[-101,29,-152,44,-183,53,3.0]];
  for(let i=0;i<wingF.length;i++){const [a,b,c,d,e,f,w]=wingF[i];
   brush([a,b],[c,d],[e,f],w,i%2?'cyan':'aqua',{bias:.70});
   if(detailed){brush([a-1,b+1],[c-1,d],[e+4,f],w*.20,i%2?'light':'blue');}
  }
  group('id="wing-coverts"', wingCoverts);
  path('M15 -11 Q29 -8 53 0 Q33 1 18 9 Q21 1 15 -11Z','#cc833e');
  path('M20 2 L53 0 Q35 4 19 9Z','#844b36');
  if(detailed){line('M21 -6 Q32 -4 44 -1','#f0bc68',1.1);oval(24.5,-4.1,1.7,.85,'#71462f');}
  path('M-44 -1 Q-30 -9 -23 -19 Q-8 -32 7 -23 Q15 -20 20 -11 Q10 -16 0 -13 Q-12 -10 -21 -3 Q-29 2 -44 3Z','#16464f');
  path('M-29 10 Q-17 5 -5 -4 Q5 -11 14 -6 Q18 -4 20 -1 Q9 -5 1 4 Q-11 17 -29 18 Q-21 14 -29 10Z','#f5c575');
  group('id="face-and-crest-marks"', face);
  oval(0,0,5.8,5.7,'#9a6245');oval(0,-.2,4.6,4.5,'#192e36');oval(-.92,-1.45,1.38,1.35,'#fff0cb');
 });
}
function plumage(){
 // These lateral rows turn from cheek to throat to flank; each contains separate pressed-and-lifted marks.
 const rows=[
  [[-23,18],[-7,14],[-39,38],4,3.0,'aqua'],[[-39,25],[-22,30],[-53,51],5,3.5,'cyan'],
  [[-56,35],[-39,45],[-66,65],6,3.7,'aqua'],[[-63,54],[-54,64],[-83,82],5,3.5,'cyan'],
  [[-80,69],[-71,80],[-99,93],5,3.3,'aqua'],[[-110,83],[-92,92],[-118,100],5,2.8,'light']
 ];
 for(let h=0;h<rows.length;h++){
  let [a,b,c,n,w,f]=rows[h];
  for(let i=0;i<n;i++){
   const t=i/(n-1),p=bez(a,b,c,t),s=1-.3*t;
   brush(p,plus(p,[-6*s,6*s]),plus(p,[-16*s,9*s]),w*s,f,{bias:.64});
   if(i%2===0)brush(plus(p,[-1,.7]),plus(p,[-3.5,3.8]),plus(p,[-8,5.7]),.7,'light');
  }
 }
 for(let i=0;i<9;i++){
  const p=[-18-i*7,12+i*.85+2*Math.sin(i*.55)];
  brush(p,plus(p,[-5,3]),plus(p,[-12,4.2]),2.2,i%3?'blue':'aqua');
 }
 for(let i=0;i<7;i++){const p=[-118-i*6,96-i*1.65];brush(p,plus(p,[-3,4]),plus(p,[-12,4]),1.45,'olive');}
}
function wingCoverts(){
 // Arching coverts and paired hook marks are grouped around the shoulder.
 const tiers=[
  [[-85,32],[-91,44],[-103,51],4,1],
  [[-101,28],[-105,43],[-124,56],5,.92],
  [[-115,29],[-125,45],[-142,58],5,.78],
  [[-131,34],[-143,44],[-161,57],5,.62]
 ];
 tiers.reverse().forEach(([a,b,c,n,scale],j)=>{
  for(let i=0;i<n;i++){
   const p=bez(a,b,c,i/(n-1)),s=scale*(.94+.075*Math.sin(i));
   brush(p,plus(p,[-2*s,4*s]),plus(p,[-15*s,4.7*s]),3.5*s,i%3===0?'cyan':'aqua',{bias:.51});
   brush(plus(p,[-.5*s,.35*s]),plus(p,[-4*s,2.3*s]),plus(p,[-9*s,2.5*s]),1.12*s,i%2?'blue':'light');
  }
 });
 for(let j=0;j<4;j++){
  const p=[-153-j*12,64+j*3];
  brush(p,plus(p,[-7,4]),plus(p,[-25,5]),1.24,'light');
 }
}
function face(){
 for(let i=0;i<6;i++){let p=[-2-i*5,-19+Math.pow(i,1.4)*1.5];
  brush(p,plus(p,[-3.5,-1.8]),plus(p,[-9,0]),1.45,i%2?'cyan':'aqua');}
 for(let i=0;i<5;i++){let p=[-4-i*2.7,9+i*1.7];
  brush(p,plus(p,[-2.8,2.7]),plus(p,[-8.2,4.4]),1.4,i%2?'cream':'rust');}
 line('M-13 -4 Q-4 -10 4 -8','#efd59f',1.32);
 line('M4 6 Q-4 12 -13 12','#235765',1.20);
 // A split backswept crest rejoins the nape, following the blue and ochre loads of the body.
 brush([-12,-23],[-26,-34],[-40,-28],2.8,'blue');
 brush([-15,-22],[-31,-31],[-46,-22],2.3,'aqua');
 brush([-20,-19],[-37,-24],[-49,-16],1.5,'blue');
}
function commaBud(x,y,a,s,which='peach'){
 group(tr(x,y,a,s),()=>{
  brush([0,1],[-5,-4],[-7,-13],3,'pine');brush([1,1],[5,-3],[8,-11],2.3,'olive');
  brush([-3,-3],[-8,-13],[-4,-19],3.7,which);
  brush([0,-4],[1,-16],[5,-23],4.2,which);
  brush([1,-3],[6,-9],[8,-15],2.7,'cream');
 });
}
function featherLeaf(x,y,a,len,halfwidth,f='pine'){
 group(tr(x,y,a),()=>{
  const tip=[len,-len*.05];
  brush([0,0],[len*.53,-len*.14],tip,1.1,'olive');
  const count=6;
  for(let j=0;j<count;j++){
   const t=j/(count-1),x0=len*(.06+t*.73),reach=len*(.43-.19*t),w=halfwidth*(.85+.32*Math.sin(Math.PI*t))*(1-.57*t);
   for(let sign of [-1,1]){
    const u=sign===1?1:.89;
    brush([x0,-len*.024],[x0+reach*.42,sign*w*.33-len*.06],[x0+reach*u,sign*w-len*.065],w*.26,f,{bias:.58});
   }
  }
  brush([len*.61,-len*.08],[len*.85,-len*.16],[len,-len*.05],halfwidth*.18,'olive');
 });
}
function curl(d,w=1,c='#79864c'){line(d,c,w)}
function ornament(){
 group('id="bud-sprays-and-combs"',()=>{
  // Left gathering: small buds rise from the youngest curving stem, opposite a dense fan of leaves.
  stem('M186 327 C173 295 136 285 110 296 C94 304 76 300 70 289',1.7);
  featherLeaf(131,289,-164,46,10,'pine');leaf(115,295,148,32,5.5,'olive');commaBud(73,292,-30,.80,'pink');
  
  featherLeaf(171,207,-48,54,10,'leaf');leaf(191,193,16,32,5);commaBud(231,177,24,.73,'peach');
  curl('M167 216 C190 206 203 219 217 212 Q230 204 220 201 Q216 202 218 205',1.2);
  stem('M129 188 C113 172 110 160 109 147',1.4);commaBud(109,147,-26,.65);
  leaf(112,159,-158,20,4,'olive');featherLeaf(192,355,134,58,13,'leaf');
  stem('M104 424 Q77 431 56 420 Q46 414 49 404',1.5);commaBud(49,404,-17,.62,'cream');
  curl('M78 431 C58 441 42 447 29 443 Q24 440 28 437',1.0);
  // Under-tail pendant turns away from the quills and unfurls two amber buds.
  stem('M245 431 C249 452 240 467 226 472',1.15);commaBud(226,472,-112,.68,'cream');
  featherLeaf(248,446,59,32,7,'olive');
  // Right crown builds up, away from the open interval in front of the beak.
  stem('M784 181 C788 151 782 128 772 110 Q760 91 771 78',1.7);
  commaBud(771,80,-8,.88,'pink');featherLeaf(785,143,-98,47,9,'leaf');
  stem('M803 152 C828 155 836 173 849 181 Q859 187 867 180',1.6);
  leaf(839,171,57,30,5.8,'olive');commaBud(865,181,71,.78,'peach');
  curl('M852 115 C872 91 864 76 872 67 Q881 56 887 64 Q888 70 882 69',1.15);
  featherLeaf(736,224,-26,55,10,'pine');
  stem('M893 175 Q921 173 939 181',1.45);leaf(923,175,-23,35,5.9,'olive');
  // Fruit-bearing stem, with only small local growth above the hanging fruit.
  stem('M716 141 Q703 126 707 108',1.25);commaBud(707,110,-15,.66,'cream');leaf(707,123,-140,20,3.6,'olive');
  // Lower-right peony carries the heavier cluster. Its opposite spray is much more open.
  stem('M737 332 C750 316 780 302 798 310 Q807 314 815 305',1.7);
  featherLeaf(755,316,-40,53,10,'pine');commaBud(816,305,28,.82,'pink');
  stem('M781 362 C796 338 813 329 834 332',1.5);leaf(812,336,-36,38,6,'leaf');commaBud(834,332,76,.63,'peach');
  stem('M843 384 Q869 403 895 407 Q913 407 922 396',1.75);
  featherLeaf(868,398,36,53,10,'leaf');leaf(902,407,-15,29,5);commaBud(920,398,28,.60,'cream');
  curl('M849 384 C877 376 886 349 899 344 Q911 338 916 346 Q916 353 910 352',1.1);
  featherLeaf(755,376,84,46,8,'olive');leaf(708,444,103,38,6,'pine');
  stem('M701 448 C689 462 694 475 681 485',1.3);commaBud(681,485,-129,.64,'peach');
 });
}
function stem(d,w=2.6,c='#647842'){line(d,c,w)}
function mainStem(d){
 const nums=d.match(/[-.\d]+/g).map(Number);let p=nums.splice(0,2),track=[p];
 while(nums.length){const c=nums.splice(0,2),e=nums.splice(0,2),q=nums.splice(0,2);for(let k=1;k<=18;k++)track.push(cubic(p,c,e,q,k/18));p=q;}
 const left=[],right=[],light=[];
 track.forEach((p,i)=>{const a=track[Math.max(0,i-1)],b=track[Math.min(track.length-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],len=Math.hypot(dx,dy)||1,t=i/(track.length-1);
  const w=.23+2.75*Math.pow(Math.sin(Math.PI*t),.43),nx=-dy/len*w,ny=dx/len*w;
  left.push([p[0]+nx,p[1]+ny]);right.push([p[0]-nx,p[1]-ny]);light.push([p[0]-nx*.35,p[1]-ny*.35]);});
 path('M'+left.map(pt).join('L')+'L'+right.reverse().map(pt).join('L')+'Z', '#49694c');
 line('M'+light.slice(5,-5).map(pt).join('L'),'#a4a462',1.06);
}
function target(x,y,r=11){group('id="first-ripe-berry"', () => berry(x,y,r,true));}
function ascending(){
 const x=575,y=190,s=1.14,tx=x+53*s+config.gap+13;
 group('id="ascending-branch"',()=>{
  stem('M155 237 C169 208 188 191 213 188 Q230 184 231 174',1.6);
  mainStem('M62 438 C144 419 229 373 310 351 C360 338 401 326 436 325 C452 325 464 327 476 327 C557 329 594 313 654 280 C731 239 762 219 799 157 C823 117 866 98 914 88');
  stem('M738 229 C753 194 748 167 725 147 C704 128 679 138 '+fmt(tx+5)+' 168 Q'+fmt(tx-1)+' 180 '+fmt(tx)+' 190',3.1);
  stem('M622 298 C672 291 714 319 752 345 C797 376 835 391 895 383',3.6);
  stem('M743 338 C754 369 744 405 723 427 C710 441 688 457 668 462',2.3);
  stem('M805 148 C851 150 880 156 912 186',2.1);
  stem('M197 394 C193 344 185 301 164 271 C141 237 120 228 98 222',3.2);
  stem('M170 281 C170 251 162 220 144 202 C127 182 113 173 85 168',2.1);
  stem('M232 378 C228 412 248 437 279 445',2.4);
  stem('M122 417 Q102 392 69 387',2);
 });
 group('id="botanical-ornament"',()=>{
  flower(151,239,65,-29,'pink');flower(84,168,33,-9,'cream','rosette');
  spray(149,207,-97,66,.88,'pine');spray(126,241,-153,62,.77);fruitSprig(101,225,-63,.78);
  leaf(180,302,-66,62,10);spray(99,397,-137,56,.73,'olive');
  spray(254,438,15,59,.79,'pine');fruitSprig(280,445,108,.89);
  flower(840,113,59,25,'peach');spray(856,107,-29,70,.83,'pine');
  spray(780,182,-74,74,.71,'leaf');leaf(735,159,-97,51,8,'olive');
  spray(875,163,15,56,.79);fruitSprig(912,186,125,.88);
  flower(816,375,67,55,'pink');spray(848,386,-19,70,.87,'pine');
  flower(721,427,40,136,'cream','rosette');spray(714,437,143,72,.91,'leaf');
  leaf(760,349,-44,69,10,'olive');leaf(733,334,-64,57,8);
  fruitSprig(696,307,9,.88);
 });
 if(detailed)ornament();bird(x,y,s,1,3);target(tx,y,13);
}
ascending();
const width = 2560;
let speckles='';
if(detailed){
 let fibers=[];for(let i=0;i<12500;i++){const x=rand()*1000,y=rand()*562.5,w=.09+.40*rand();fibers.push('M'+fmt(x)+' '+fmt(y)+'l'+fmt(w)+' '+fmt((rand()-.5)*.26));}
 speckles='<path d="'+fibers.join('')+'" fill="none" stroke="#9b8055" opacity=".13" stroke-width=".26" stroke-linecap="round"/>';
}
const svg='<svg xmlns="http://www.w3.org/2000/svg" width="'+width+'" height="'+1440+'" viewBox="0 0 1000 562.5"><defs>'+defs.join('')+'</defs><rect width="1000" height="562.5" fill="'+config.paper+'"/>'+nodes.join('')+speckles+'</svg>';
const document = svg.replace(/></g, '>\n<') + '\n';
if (require.main === module) {
  const destination = process.argv[2] || nodePath.join(__dirname, 'painting.svg');
  fs.writeFileSync(destination, document);
}
module.exports = document;
