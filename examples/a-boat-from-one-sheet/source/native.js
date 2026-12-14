const fs=require('fs');
const {fontFiles}=require('./font-assets.cjs');
const {Resvg}=require('@resvg/resvg-js');
const g=require('./geometry.js'),s=require('./settings.json');
const S='Liberation Sans',M='Liberation Mono',I='Liberation Serif';
const fmt=x=>Math.round(x*1000)/1000, pts=p=>p.map(v=>v.slice(0,2).map(fmt).join(',')).join(' ');
const e=t=>String(t).replaceAll('&','&amp;').replaceAll('<','&lt;');
const P=(p,f,edge=s.ink,w=1)=>'<polygon points="'+pts(p)+'" fill="'+f+'" stroke="'+edge+'" stroke-width="'+w+'" stroke-linejoin="round"/>';
const pathD=(d,stroke=s.ink,sw=1,fill='none',extra='')=>'<path d="'+d+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+sw+'" stroke-linecap="round" stroke-linejoin="round" '+extra+'/>';
const Ln=(x1,y1,x2,y2,c=s.ink,w=1,extra='')=>pathD('M'+x1+' '+y1+'L'+x2+' '+y2,c,w,'none',extra);
const tx=(x,y,txt,sz=12,col=s.ink,f=S,opts='')=>'<text x="'+x+'" y="'+y+'" font-family="'+f+'" font-size="'+sz+'" fill="'+col+'" '+opts+'>'+e(txt)+'</text>';
const group=(x,y,k,body)=>'<g transform="translate('+x+' '+y+') scale('+k+')">'+body+'</g>';
const bx=(x,y,w,h,fill)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+fill+'"/>';
const dashed='stroke-dasharray="3.5 3"';
const circle=(x,y,r,fill)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+fill+'"/>';
const tip=(x,y,ang,sz=5,c=s.accent)=>{const a=ang*Math.PI/180;return P([[x,y],[x-sz*Math.cos(a-.45),y-sz*Math.sin(a-.45)],[x-sz*.76*Math.cos(a),y-sz*.76*Math.sin(a)],[x-sz*Math.cos(a+.45),y-sz*Math.sin(a+.45)]],c,c,.45)};
function arr(x1,y1,cx,cy,x2,y2,sz=6,c=s.accent){return pathD('M'+x1+' '+y1+' Q'+cx+' '+cy+' '+x2+' '+y2,c,1.65)+tip(x2,y2,Math.atan2(y2-cy,x2-cx)*180/Math.PI,sz,c)}
const light=g.norm([-.5,-.6,1]);
const shade=(col,d)=>{const a=col.slice(1).match(/../g).map(x=>parseInt(x,16)); return '#'+a.map(v=>Math.min(255,Math.max(0,Math.round(v*d))).toString(16).padStart(2,'0')).join('')};
let uid=0;
function model(mesh,cam,ox,oy,sc,type='boat',detail=false){
 const camera=g.camera(...cam),p=v=>{const [x,y,z]=camera.project(v);return [ox+x*sc,oy+y*sc,z]};
 let out=''; const aperture=mesh.rim.map(p);
 // Faces of the hull fall into three non-interpenetrating groups from this front-quarter view.
 // For an upturned pocket, each visible triangle terminates on the same four shared rim vertices.
 const faces=type==='boat'?mesh.faces:mesh.faces.slice().sort((a,b)=>a.pts.reduce((s,v)=>s+p(v)[2],0)-b.pts.reduce((s,v)=>s+p(v)[2],0));
 for (const f of faces){
 const q=f.pts.map(p),normal=g.norm(g.cross(g.sub(f.pts[1],f.pts[0]),g.sub(f.pts[2],f.pts[0]))),n=g.dot(normal,camera.eye)<0?g.mul(normal,-1):normal;
 const tone=shade(s[f.paint],.91+.09*Math.max(0,g.dot(n,light)));
 out+=P(q,tone,s.ink,type==='boat'?(detail?1.25:1.05):.9);
 if(detail){
 const clip='face'+ ++uid;
 out+='<defs><clipPath id="'+clip+'"><polygon points="'+pts(q)+'"/></clipPath></defs><g clip-path="url(#'+clip+')">';
 if(f.id==='nearLeft'||f.id==='nearRight'){
 const a=f.id==='nearLeft'?q[0]:q[0],b=f.id==='nearLeft'?q[3]:q[3];
 for(const off of [0.014,.027]){const aa=g.lerp(f.pts[0],f.pts[1],off).slice(0,3),bb=g.lerp(f.pts[3],f.pts[2],off).slice(0,3);const A=p(aa),B=p(bb);out+=Ln(A[0],A[1],B[0],B[1],s.muted,.4)}
 }
 if(f.paint==='shadow'||f.id==='peakRight'){
 const lo=Math.min(...q.map(v=>v[0])),hi=Math.max(...q.map(v=>v[0])),bot=Math.max(...q.map(v=>v[1])),h=Math.max(...q.map(v=>v[1]))-Math.min(...q.map(v=>v[1]));
 for(let xx=lo-h;xx<hi;xx+=4.1)out+=Ln(xx,bot,xx+h*.63,bot-h,s.muted,.38,'opacity=".54"');
 }
 out+='</g>';
 }
 }
 return {out,aperture,peak:p(mesh.top)};
}
const doc=(w,h,body)=>'<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'">'+body+'</svg>';
function png(svg,file,width){
  const renderer=new Resvg(svg,{fitTo:{mode:'width',value:width},font:{loadSystemFonts:false,fontFiles:fontFiles('fonts')}});
  fs.writeFileSync(file,renderer.render().asPng());
}
module.exports={s,S,M,I,fmt,pts,P,pathD,Ln,tx,group,bx,dashed,circle,tip,arr,model,doc,png,shade};
