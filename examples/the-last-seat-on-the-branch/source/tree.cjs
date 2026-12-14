const {path:P,line:L,group,transform,pointList,number:f,random}=require('./drawing.cjs');
const {plane,barkOutline,barkLine,surface}=require('./scene.cjs');

function spray(x,y,angle,size,leaves,k,detail,continuousTip=false){
 let s=P('M-3 2 Q44 -1 106 -39 Q61 -7 0 5Z',k.leafDark);
 if(continuousTip){
  // Taper through the bases; the last leaf grows at the end of the same shoot.
  const nodes=[[0,1],...leaves.map(leaf=>leaf.slice(0,2))];
  const edge=sign=>nodes.map(([x,y],i)=>[x,y+sign*(1.18-.91*i/(nodes.length-1))]);
  s=P('M'+pointList(edge(-1))+' L'+pointList(edge(1).reverse())+'Z',k.leafDark);
 }
 for(const [px,py,d,len,w,color] of leaves){
  let blade=P('M0 0 Q'+f(len*.12)+' '+f(-w*.8)+' '+f(len*.51)+' '+f(-w*.6)+' Q'+f(len*.78)+' '+f(-w*.32)+' '+len+' -1 Q'+f(len*.61)+' '+f(w*.88)+' '+f(len*.32)+' '+f(w*.56)+' Q'+f(len*.12)+' '+f(w*.33)+' 0 0Z',k[color]);
  if(detail && len>29)blade+=P('M1 0 Q'+f(len*.40)+' '+f(-w*.13)+' '+f(len*.84)+' -.8 Q'+f(len*.35)+' '+f(w*.08)+' 1 .75Z',color==='leafLight'?k.leaf:k.leafLight);
  s+=transform(blade,'translate('+px+' '+py+') rotate('+d+')');
 }
 return transform(s,'translate('+x+' '+y+') rotate('+angle+') scale('+size+')');
}
const hanging=[[10,0,-79,40,21,'leafDark'],[28,-3,33,48,22,'leaf'],[46,-9,-72,42,21,'leafLight'],[65,-16,20,40,17,'leaf'],[79,-23,-60,30,16,'leafDark'],[96,-31,-12,33,18,'leaf']];
const upright=[[6,0,-85,39,19,'leaf'],[25,-3,36,46,21,'leafDark'],[36,-6,-74,48,18,'leafLight'],[61,-15,27,37,16,'leafLight'],[77,-22,-61,37,17,'leaf'],[93,-30,-20,33,14,'leafDark']];
function forest(project,k,def,detail){
 const shape='M-164 751 C-58 590 75 466 88 351 C97 285 59 239 11 211 Q-35 184 -96 169 L-93 116 Q18 143 94 221 Q104 150 60 99 Q25 57 -50 26 L-52 -54 Q47 -36 104 29 Q145 62 204 51 Q275 38 325 -25 L351 -36 Q312 39 249 62 Q199 83 137 78 Q165 143 154 221 Q147 267 131 332 Q111 429 123 546 L131 749Z';
 def.push('<clipPath id="trunkCut">'+P(shape,'white')+'</clipPath>');
 let ink=P(shape,k.wood);
 if(detail){
  let cuts=P('M73 61 Q141 95 139 159 Q138 218 110 295 Q137 184 126 135 Q115 91 73 61Z',k.woodLight);
  cuts+=P('M4 518 Q75 420 96 341 Q93 404 42 497 L-7 577Z',k.woodLight);
  for(const d of ['M59 45 Q104 66 122 96','M93 62 Q152 83 206 66','M118 243 Q106 283 105 303','M1 564 Q30 526 47 501 M63 478 Q76 453 82 438','M105 423 Q97 463 94 504','M7 178 Q43 192 77 230']){
   cuts+=L(d,k.woodCut,.95,'opacity=".57"');
  }
  ink+=group(cuts,'clip-path="url(#trunkCut)"');
 }
 let result=plane(project,[0,0,-55],ink,undefined,undefined,'tree-fork');
 // Each stem enters a fork in the wood instead of floating beside the trunk.
 const pendent=[...hanging.slice(0,-1),[107,-32,-8,32,17,'leaf']];
 let crown=spray(151,72,39,1.09,pendent,k,detail,true)+spray(238,59,7,.91,upright,k,detail)
  +spray(132,187,-103,.90,upright,k,detail)+spray(55,196,184,1.13,hanging,k,detail);
 crown+=spray(80,445,144,1.16,upright,k,detail);
 return result+plane(project,[0,0,-50],crown,undefined,undefined,'leaf-sprays');
}
function perch(project,g,k,def,detail){
 const boundary=barkOutline(project,g);
 def.push('<clipPath id="perchCut">'+P(boundary,'white')+'</clipPath>');
 let s=P(boundary,k.wood);
 if(detail){
  const woodline=(t0,t1,base,wave=0,freq=1,phase=0)=>barkLine(project,g,t0,t1,u=>base+wave*Math.sin(u*Math.PI*freq+phase));
  function ribbon(a,b,theta,delta,amplitude,wave,phase,color){
   const edge=(u,side)=>project(surface(a+(b-a)*u,theta+amplitude*Math.sin(u*Math.PI*wave+phase)+side*delta*Math.sin(Math.PI*u)**.65,g));
   const side=sign=>Array.from({length:70},(_,i)=>edge(i/69,sign));
   return P('M'+pointList(side(-1))+' L'+pointList(side(1).reverse())+'Z',color);
  }
  let grain=ribbon(.06,.94,.52,.19,.12,3,1,k.woodLight);
  grain+=ribbon(.18,.79,1.53,.19,.21,3,.6,k.woodMid);
  grain+=ribbon(.22,.74,2.09,.08,.14,2,1,k.woodLight);
  for(const [a,b,angle,wave,fre,w] of [[.06,.22,1.0,.17,1.1,1.1],[.16,.32,1.19,.23,1.6,.8],[.24,.38,2.40,.15,1.2,.9],[.44,.56,2.13,.16,.8,.9],[.46,.57,2.38,.16,.9,.7],[.51,.67,1.0,.11,1.2,.8],[.78,.92,1.3,.23,1.2,.86],[.83,.97,.81,.05,2,.70]]){
   grain+=L(woodline(a,b,angle,wave,fre),k.woodCut,w,'opacity=".74"');
  }
  // Two eyes in the wood, drawn on a common cylindrical surface with the long fibres.
  function knot(t,width,ang,dphi,inkColor){
   const pts=[];for(let i=0;i<=90;i++){
    const a=i*2*Math.PI/90,c=Math.cos(a),sn=Math.sin(a);
    pts.push(project(surface(t+width*c,ang+dphi*sn*(.30+.70*Math.abs(sn))+.08*c,g)));
   }
   return P('M'+pointList(pts)+'Z',inkColor);
  }
  grain+=knot(.710,.049,1.49,.29,k.woodLight)+knot(.708,.036,1.50,.21,k.wood)+knot(.706,.016,1.51,.10,k.woodCut);
  grain+=knot(.192,.042,1.53,.23,k.woodLight)+knot(.194,.029,1.56,.13,k.wood);
  // Short nicks cluster at bends; most of the top lip stays uninterrupted.
  const rng=random(7624);
  for(const [t0,extent,count] of [[.235,.078,13],[.371,.038,8],[.61,.047,10],[.766,.050,7],[.887,.033,4]]){
   for(let i=0;i<count;i++){
    const t=t0+extent*rng(),a=.61+1.69*rng(),len=.002+rng()*.007;
    grain+=ribbon(t,t+len,a,.01+.022*rng(),.025,1,0,i%3?k.woodLight:k.woodCut);
   }
  }
  s+=group(grain,'clip-path="url(#perchCut)"');
 }
 return group(s,'id="loaded-perch"');
}
module.exports={forest,perch};
