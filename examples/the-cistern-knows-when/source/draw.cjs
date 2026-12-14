const fs=require("fs");
const {fontFiles}=require("./font-assets.cjs");
const {Resvg}=require("@resvg/resvg-js");
const P=require("./parameters.json"), L=P.lever, F=P.float;
const n=v=>Number(v.toFixed(2)), rad=d=>Math.PI*d/180;
const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;");
const attr=a=>Object.entries(a).filter(([k,v])=>v!==undefined).map(([k,v])=>' '+k+'="'+esc(v)+'"').join('');
const tag=(k,a={},body="")=>'<'+k+attr(a)+'>'+body+'</'+k+'>';
const group=(id,body,more={})=>tag('g',{id,...more},body);
const line=(pts,c,w,extra={})=>tag('polyline',{points:pts.map(p=>p.map(n).join(',')).join(' '),fill:'none',stroke:c,'stroke-width':w,'stroke-linecap':'round','stroke-linejoin':'round',...extra});
const poly=(pts,c,k='none',w=1)=>tag('polygon',{points:pts.map(p=>p.map(n).join(',')).join(' '),fill:c,stroke:k,'stroke-width':w,'stroke-linejoin':'round'});
const rect=(x,y,w,h,c,extra={})=>tag('rect',{x,y,width:w,height:h,fill:c,...extra});
const ell=(x,y,rx,ry,c,k='none',w=1,extra={})=>tag('ellipse',{cx:n(x),cy:n(y),rx:n(rx),ry:n(ry),fill:c,stroke:k,'stroke-width':w,...extra});
const text=(x,y,s,size,opts={})=>tag('text',{x:n(x),y:n(y),'font-family':opts.serif?'Liberation Serif':'Liberation Sans','font-size':size,'font-weight':opts.bold?'bold':'normal',fill:opts.color||P.ink,'letter-spacing':opts.track||0,'text-anchor':opts.anchor||'start'},esc(s));
const pathD=(d,c,k='none',w=1,extra={})=>tag('path',{d,fill:c,stroke:k,'stroke-width':w,...extra});
const svg=(w,h,body)=>'<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'">'+body+'</svg>';
const mix=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.slice(i,i+2),16)*(1-t)+parseInt(b.slice(i,i+2),16)*t).toString(16).padStart(2,'0')).join('');
function render(s,file,width){
 const fonts=fontFiles('fonts');
 const png=new Resvg(s,{fitTo:{mode:'width',value:width},font:{loadSystemFonts:false,fontFiles:fonts}}).render().asPng();fs.writeFileSync(file,png);
}
function cam(az,el){
 const a=rad(az),e=rad(el);return {
 p:([x,y,z])=>[x*Math.cos(a)-z*Math.sin(a),-y*Math.cos(e)+(x*Math.sin(a)+z*Math.cos(a))*Math.sin(e)],
 d:([x,y,z])=>y*Math.sin(e)+(x*Math.sin(a)+z*Math.cos(a))*Math.cos(e),
 normal:[Math.sin(a)*Math.cos(e), Math.sin(e),Math.cos(a)*Math.cos(e)]
 };
}
const plus=(p,q)=>p.map((v,i)=>v+q[i]);
function scene(c,open,detail=0){
 const t=rad(open?L.openAngle:L.closedAngle), hp=[L.pivotX,L.pivotY,0], arm=(u,v=0,z=0)=>[hp[0]+u*Math.cos(t)-v*Math.sin(t),hp[1]+u*Math.sin(t)+v*Math.cos(t),z];
 const ctr=arm(L.longArm), left=arm(-L.shortArm), bottom=arm(-L.shortArm,-L.padDepth), inletX=L.pivotX-L.shortArm, seatY=L.pivotY-L.padDepth, waterY=ctr[1]-L.immersionOffset;
 const p=c.p, proj=arr=>arr.map(p), pl=(pts,fill,k='none',w=1)=>poly(proj(pts),fill,k,w), ln=(pts,k,w,opts)=>line(proj(pts),k,w,opts);
 const C=(pt,rx,ry,color,stroke='none',w=1)=>ell(...p(pt),rx,ry,color,stroke,w);
 const Z=36, xmin=3,xmax=411,y0=16,yt=258, rear=-45;
 let tank='',water='',parts='',ball='',flow='';
 const pt=(x,y,z=0)=>[x,y,z], quad=(x1,y1,x2,y2,z)=>[pt(x1,y1,z),pt(x2,y1,z),pt(x2,y2,z),pt(x1,y2,z)];
 tank+=pl(quad(xmin,yt,xmax,y0,rear),'#eff2e4','#8aa596',1.15);
 tank+=pl([pt(xmin,y0,Z),pt(xmin,y0,rear),pt(xmin,yt,rear),pt(xmin,yt,Z)],'#d1dece','#92a69a',1.15);
 tank+=pl([pt(xmax,y0,Z),pt(xmax,y0,rear),pt(xmax,yt,rear),pt(xmax,yt,Z)],'#d5e1d0','#8aa596',1.15);
 water+=pl(quad(xmin,waterY,xmax,y0,rear),'#9dcac0');
 water+=pl([pt(xmin,waterY,Z),pt(xmin,waterY,rear),pt(xmax,waterY,rear),pt(xmax,waterY,Z)],'#b9dcd0','#82b9b0',.7);
 water+=pl(quad(xmin,waterY,xmax,y0,Z),P.water);
 if(detail)for(let j=0;j<11;j++){
  let x=127+(j*71)%257,y=y0+10+(j*31)%Math.max(10,waterY-y0-18);
  water+=ln([pt(x,y,Z),pt(x+4+j%8,y,Z)],'#91c1b7',.7);
 }
 // Open-front cutaway of the fixed inlet: top lips bound the fluid channel.
 const dx=15, bore=7.8;
 const metal=(pts,fill,k=P.ink,w=1.4)=>pl(pts,fill,k,w);
 // Hollow pipe is sectioned along the front plane, so its channel and input can be followed.
 for (const side of [-1,1]){
  let a=inletX+side*bore,b=inletX+side*dx;
  parts+=metal(quad(a,seatY,b,y0-8,0),side<0?'#53776c':'#78988a');
  if(detail)for(let y=y0-6;y<seatY-3;y+=5)parts+=ln([pt(a,y),pt(b,y+4)],'#9cad94',.52);
 }
 parts+=pl(quad(inletX-bore,seatY,inletX+bore,y0-7,0),'#8ac9c7');
 parts+=ln([pt(inletX-bore,seatY),pt(inletX-bore,y0-7)],'#315b58',1.3);
 parts+=ln([pt(inletX+bore,seatY),pt(inletX+bore,y0-7)],'#315b58',1.3);
 // Cast a fixed web back from the riser to the bearing, leaving the mouth unobscured.
 parts+=metal([pt(inletX+dx,seatY-36,-8),pt(L.pivotX-3,L.pivotY+5,-8),pt(L.pivotX+8,L.pivotY-7,-8),pt(inletX+dx,seatY-50,-8)],'#608677');
 parts+=ln([pt(inletX+dx+2,seatY-42,-7),pt(L.pivotX,L.pivotY-2,-7)],'#a3b9a3',1.2);
 for(let side of [-1,1]){
  let a=inletX+side*(bore-.5),b=inletX+side*19;
  parts+=metal(quad(a,seatY,b,seatY-5,1),'#d5ba77');
 }
 if(open){
  // Parabolic jet from the open bore: pressure raises the water, gravity returns it to the surface.
  let jet=[]; for(let i=0;i<=50;i++){let tm=i/50;let T=(51+Math.sqrt(51*51+2*280*(seatY-waterY)))/280;let u=tm*T;jet.push(pt(inletX-72*u,seatY+51*u-140*u*u,1.8));}
  flow+=ln(jet,P.wet,7);flow+=ln(jet.map(v=>plus(v,[-.9,0,.8])),'#bce4d6',1.5);
  const imp=jet.at(-1);flow+=C(plus(imp,[0,0,.4]),13,2.4,'none','#5a9d98',1.15);
  for(let h=45;h<seatY-15;h+=52){let v=p(pt(inletX,h,2));flow+=line([[v[0],v[1]+7],[v[0],v[1]-6]],'#217d81',2);flow+=line([[v[0]-3,v[1]-2],[v[0],v[1]-6],[v[0]+3,v[1]-2]],'#217d81',2);}
 }
 if(detail>=2){
  // Rolled bronze nozzle, cut through to expose the open bore.
  for(const k of [-1,1]){
   parts+=metal([pt(inletX+k*8,seatY,2.1),pt(inletX+k*19,seatY,2.1),pt(inletX+k*17,seatY-4.5,2.1),pt(inletX+k*9,seatY-4.5,2.1)],'#e0c58a',P.ink,1);
   for(let m=1;m<=3;m++)parts+=ln([pt(inletX+k*(9+m*2),seatY-3.4,2.4),pt(inletX+k*(10+m*2),seatY-.5,2.4)],'#a28755',.67);
   const near=inletX+k*(dx+.4);
   parts+=metal([pt(near,seatY-31,1),pt(near+k*3,seatY-33,1),pt(near+k*3,seatY-49,1),pt(near,seatY-51,1)],'#698a76','#365a4f',.75);
  }
  // Tapered reinforcing rib on the cast bearing support.
  const rib=[pt(inletX+dx+4,seatY-42,-5),pt(L.pivotX-4,L.pivotY-4,-5),pt(L.pivotX-7,L.pivotY-11,-5)];
  parts+=metal(rib,'#8ca690','#577769',.7);
  const seatBare=[pt(inletX-8,seatY,1),pt(inletX-5,seatY,-6),pt(inletX+4,seatY,-8),pt(inletX+8,seatY,-1)];
  parts+=ln(seatBare,'#436c64',1.1);
 }
 const fixed=parts;parts='';
 const linkage=metal([arm(-L.shortArm-5,4,3),arm(-7,6.6,3),arm(8,5,3),arm(151,2.4,3),arm(151,-2.4,3),arm(9,-5.4,3),arm(-7,-6,3),arm(-L.shortArm-5,-3.5,3)],P.brass);
 parts+=linkage+ln([arm(-L.shortArm,2.6,4),arm(0,3,4),arm(146,.8,4)],'#f2d6a2',1.05);
 parts+=metal([arm(-L.shortArm-8,0,3.2),arm(-L.shortArm+8,0,3.2),arm(-L.shortArm+8,-8,3.2),arm(-L.shortArm-8,-8,3.2)],'#a37f4c');
 parts+=metal([arm(-L.shortArm-19,-7,3.3),arm(-L.shortArm+19,-7,3.3),arm(-L.shortArm+19,-L.padDepth,3.3),arm(-L.shortArm-19,-L.padDepth,3.3)],'#293e37');
 parts+=C([L.pivotX,L.pivotY,4],8.1,8,'#455e4c',P.ink,1.45)+C([L.pivotX,L.pivotY,5],4.1,4.1,'#d8c083',P.ink,.9);
 if(detail)parts+=ln([pt(L.pivotX-2,L.pivotY-1,6),pt(L.pivotX+2,L.pivotY+1,6)],'#576859',.85);
 // Solid ellipsoid; sample its analytic projected boundary and a projected axial seam.
 const rx=F.radiusX,ry=F.radiusY,rz=F.radiusZ, face=(u,v,w)=>arm(L.longArm+u*rx,v*ry,w*rz);
 const center=p(ctr),cx=center[0],cy=center[1],axes=[face(1,0,0),face(0,1,0),face(0,0,1)].map(q=>p(q).map((v,i)=>v-center[i]));
 const boundary=[];for(let i=0;i<=128;i++){let k=i*2*Math.PI/128,A=Math.cos(k),B=Math.sin(k),u=axes.map(a=>a[0]*A+a[1]*B),den=Math.hypot(...u);boundary.push([cx+u.reduce((s,v,j)=>s+axes[j][0]*v/den,0),cy+u.reduce((s,v,j)=>s+axes[j][1]*v/den,0)]);}
 const id=open?'open':'closed',gId='copper-'+id;
 const light=c.p([-.56,.85,.49]),gradientX=(.5+.26*light[0])*100,gradientY=(.48+.31*light[1])*100;
 ball+=tag('defs',{},tag('radialGradient',{id:gId,cx:n(gradientX)+'%',cy:n(gradientY)+'%',r:'86%'},[['0%','#f3c684'],['40%',P.copper],['74%','#af6d42'],['100%','#84553c']].map(([offset,color])=>tag('stop',{offset,'stop-color':color})).join('')));
 ball+=poly(boundary,'url(#'+gId+')',P.ink,1.5);
 // Lathed shell with pressed equatorial seam and ferrule at the threaded connection.
 for(const a of detail?[-.86,-.08,-.04,.84]:[-.05]){
  let pts=[];for(let i=0;i<=128;i++){
   let k=i*2*Math.PI/128,m=Math.sqrt(1-a*a),y=m*Math.cos(k),z=m*Math.sin(k);
   let nx=a/rx*Math.cos(t)-y/ry*Math.sin(t),ny=a/rx*Math.sin(t)+y/ry*Math.cos(t),nz=z/rz;
   if(nx*c.normal[0]+ny*c.normal[1]+nz*c.normal[2]>=0)pts.push(face(a,y,z));else if(pts.length){ball+=ln(pts,Math.abs(a)<.07?'#785336':'#b98450',Math.abs(a)<.07?1.2:.8);pts=[];}
  }if(pts.length)ball+=ln(pts,Math.abs(a)<.07?'#785336':'#b98450',Math.abs(a)<.07?1.2:.8);
 }
 if(detail){parts+=metal([arm(139,4,3.5),arm(149,5,3.5),arm(149,-5,3.5),arm(139,-4,3.5)],'#a5814c');}
 if(detail>=2){
  // Turn the float socket, central rolled seam, and the screw-slot of the hinge.
  for(let u=135;u<146;u+=2.3)parts+=ln([arm(u,-3.3,4),arm(u+.8,3.1,4)],'#735535',.65);
  const knuckle=p([L.pivotX,L.pivotY,6]);
  parts+=ell(...knuckle,7.2,7,'#718479','#294b41',1)+ell(...knuckle,5.05,4.9,'#c8b992','#3e5549',.8);
  parts+=line([[knuckle[0]-2.4,knuckle[1]+1.7],[knuckle[0]+2.4,knuckle[1]-1.7]],'#4b5f50',1.35);
  // Shell highlights follow the meridians of a turned and soldered float.
  const shellLine=(a,lo,hi,col,width)=>{
   const rr=Math.sqrt(1-a*a),arr=[];for(let i=0;i<=25;i++){
    const h=rad(lo+(hi-lo)*i/25);arr.push(face(a,rr*Math.cos(h),rr*Math.sin(h)));
   }return ln(arr,col,width);
  };
  ball+=shellLine(-.055,4,158,'#e6b173',1.1)+shellLine(-.015,10,160,'#845234',.9);
  for(const a of [-.88,-.845,.80,.845])ball+=shellLine(a,15,132,'#b97d50',.65);
  for(let j=0;j<4;j++){
    let ar=[];let h=rad(36+j*2);
    for(let i=0;i<20;i++){let a=-.60+i*.022,rr=Math.sqrt(1-a*a);ar.push(face(a,rr*Math.cos(h),rr*Math.sin(h)));}
    ball+=ln(ar,mix('#f3cf94',P.copper,.35+j*.12),j===0?1.1:.53);
  }
  parts+=ln([arm(-L.shortArm-16,-8.9,5.3),arm(-L.shortArm+16,-8.9,5.3)],'#627167',1);
 }
 // Liquid level at the front is transparent; front strokes carry through only at the edges.
 const front=pt(xmin,y0,Z);let outline=ln([pt(xmin,yt,Z),front,pt(xmax,y0,Z),pt(xmax,yt,Z)],'#476e61',3.2);
 const q1=p(pt(xmin,waterY,Z)),q2=p(pt(xmax,waterY,Z)),waterline=line([q1,q2],'#51938a',1.3);
 if(detail>=2){
  // The porcelain cistern is virtually sectioned along its open near plane.
  // Expose its front cut thickness on both walls and around the feed opening.
  const ceramic='#d9e1c9', edge='#748a78';
  for(const [a,b] of [[xmin-5,xmin],[xmax,xmax+5]]){
   outline+=pl(quad(a,yt,b,y0-4,Z),ceramic,edge,.9);
   for(let y=y0+8;y<yt-4;y+=8)outline+=ln([pt(a+.1,y,Z),pt(b-.1,y+3,Z)],'#9aae96',.5);
  }
  for(const [a,b] of [[xmin-5,inletX-18],[inletX+18,xmax+5]]){
   outline+=pl(quad(a,y0,b,y0-5,Z),ceramic,edge,.85);
   for(let x=a+3;x<b-5;x+=9)outline+=ln([pt(x,y0-4.5,Z),pt(x+5,y0-.5,Z)],'#94a88e',.5);
  }
  const rim=(a,b)=>tank+=pl([pt(a,yt,rear-2),pt(b,yt,rear-2),pt(b,yt,rear+3),pt(a,yt,rear+3)],'#e8ebd5',edge,.8);
  rim(xmin-4,xmax+4);
  for(const [a,b] of [[xmin-5,xmin+1],[xmax-1,xmax+5]]){
   tank+=pl([pt(a,yt,Z+1),pt(a,yt,rear-2),pt(b,yt,rear-2),pt(b,yt,Z+1)],'#eff0df',edge,.8);
   tank+=ln([pt(a,yt-3,Z),pt(a,yt-3,rear)],'#a5b49e',.75);
  }
  if(open){
    const T=(51+Math.sqrt(51*51+560*(seatY-waterY)))/280;
    const hit=pt(inletX-72*T,waterY,1.8);
    const ip=p(hit);
    for(const rr of [8.8,17,22.8]){let ar=[];for(let i=0;i<35;i++){let a=.08+i*.076;ar.push([ip[0]+rr*Math.cos(a),ip[1]+rr*.13*Math.sin(a)]);}flow+=line(ar,rr<10?'#e0eee0':'#73ada3',rr<10?1:.65);}
  }
 }
 const floor=p(pt(inletX,y0,0)),floorY=floor[1]+1.1;
 if(detail>0){
  // A contact gasket and a visible underside establish the through-floor inlet.
  outline+=ell(floor[0],floorY,20,3.7,'#617e6b','#3d5a4f',.85);
  outline+=rect(floor[0]-10,floorY-2,20,6,'#93a993',{stroke:'#455d51','stroke-width':.85});
  outline+=line([[floor[0]-8,floorY+4],[floor[0]-8,floorY+9],[floor[0]+8,floorY+9],[floor[0]+8,floorY+4]],'#455d51',1.3);
  const bp='bulb-mask-'+id;
  const mask=tag('defs',{},tag('clipPath',{id:bp},poly(boundary,'white')));
  // The intersection plane in unit-sphere coordinates gives the visible meniscus.
  const U=rx*Math.sin(t),V=ry*Math.cos(t),D=Math.hypot(U,V);
  const u0=(waterY-ctr[1])*U/(D*D),v0=(waterY-ctr[1])*V/(D*D),rr=Math.sqrt(1-u0*u0-v0*v0), wetCurve=[];
  for(let i=0;i<=48;i++){
   const ang=Math.PI*i/48;wetCurve.push(p(face(u0+rr*(V/D)*Math.cos(ang),v0-rr*(U/D)*Math.cos(ang),rr*Math.sin(ang))));
  }
  wetCurve.sort((a,b)=>a[0]-b[0]);const yb=cy+80;
  const under=[...wetCurve,[cx+100,wetCurve.at(-1)[1]],[cx+100,yb],[cx-100,yb],[cx-100,wetCurve[0][1]]];
  ball+=mask+tag('g',{'clip-path':'url(#'+bp+')'},tag('g',{opacity:.45},poly(under,'#73a998'))+line(wetCurve,'#4d8073',.8));
  if(open){
   const u=.57,q=p(pt(inletX-72*u,seatY+51*u-140*u*u,2));const v=p(pt(inletX-72*(u+.01),seatY+51*(u+.01)-140*(u+.01)**2,2));
   let vx=v[0]-q[0],vy=v[1]-q[1],norm=Math.hypot(vx,vy);vx/=norm;vy/=norm;
   flow+=line([[q[0]-4*vx+2.55*vy,q[1]-4*vy-2.55*vx],q,[q[0]-4*vx-2.55*vy,q[1]-4*vy+2.55*vx]],'#155f62',1.55);
  }
 }
 let s=group('tank-'+id,tank)+group('water-'+id,water)+group('fixed-and-moving-parts-'+id,fixed+parts)+group('flow-'+id,flow)+group('float-'+id,ball)+waterline+outline;
 return {s, layers:{tank,water,fixed,moving:parts,flow,ball,waterline,outline},p, arm,waterY,seatY,inletX,center, state:id,metrics:{leverLength:n(Math.hypot(...p(arm(L.longArm)).map((v,i)=>v-p(arm(0))[i]))),openPadGap:n(p(pt(inletX,seatY,3.3))[1]-p(bottom)[1]),levelToCentre:n(p(pt(ctr[0],waterY,Z))[1]-center[1])}};
}
module.exports={P,L,F,rad,n,tag,esc,attr,group,line,poly,rect,ell,text,pathD,svg,render,mix,cam,scene};
