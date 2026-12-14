// Geometric primitives in the 1280 × 720 drawing coordinates.
const f=n=>+n.toFixed(3);
const pt=p=>p.map(f).join(' ');
const shape=(d,fill,stroke='none',w=1,attr='')=>`<path d="${d}" fill="${fill}" stroke="${stroke}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${attr}/>`;
const line=(d,c,w,attr='')=>shape(d,'none',c,w,attr);
const circle=(x,y,r,fill,attr='')=>`<circle cx="${f(x)}" cy="${f(y)}" r="${f(r)}" fill="${fill}" ${attr}/>`;
const ellipse=(x,y,rx,ry,rot,fill,attr='')=>`<ellipse cx="${f(x)}" cy="${f(y)}" rx="${f(rx)}" ry="${f(ry)}" transform="rotate(${f(rot)} ${f(x)} ${f(y)})" fill="${fill}" ${attr}/>`;
const group=(s,t='',id='')=>`<g${t?' transform="'+t+'"':''}${id?' id="'+id+'"':''}>${s}</g>`;
const mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
const add=(a,b,s=1)=>a.map((v,i)=>v+b[i]*s);
function cubic(a,b,c,d,t){return mix(mix(mix(a,b,t),mix(b,c,t),t),mix(mix(b,c,t),mix(c,d,t),t),t)}
function smooth(pts,tension=1){
 let d='M'+pt(pts[0]);
 for(let i=0;i<pts.length-1;i++){
   const p=pts[i],q=pts[i+1],a=pts[Math.max(0,i-1)],b=pts[Math.min(pts.length-1,i+2)];
   d+='C'+pt(add(p,add(q,a,-1),tension/6))+' '+pt(add(q,add(p,b,-1),tension/6))+' '+pt(q);
 }
 return d;
}
function pointsPath(p,close=false){return 'M'+p.map(pt).join(' L')+(close?'Z':'')}
function rand(seed) {let v=seed|0; return ()=>{v=(Math.imul(v,1664525)+1013904223)|0;return (v>>>0)/4294967296}}
function curve(control,load=0,count=200){
 const spans=(control.length-1)/3;
 return Array.from({length:count+1},(_,i)=>{
  const t=i/count,k=Math.min(spans-1,Math.floor(t*spans));
  const p=cubic(...control.slice(3*k,3*k+4),t*spans-k);
  // Normalized displacement of a cantilever with load concentrated at its tip.
  p[1]+=load*t*t*(3-t)/2;
  return p;
 });
}
function atFrame(points,t) {
 const n=points.length-1,x=Math.max(0,Math.min(n,t*n)),j=Math.min(n-1,Math.floor(x));
 const pos=mix(points[j],points[j+1],x-j);
 const a=points[Math.max(0,j-1)],b=points[Math.min(n,j+1)],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy);
 return {pos,tx:dx/l,ty:dy/l,nx:-dy/l,ny:dx/l};
}
function offset(frame,n,s=0){return [frame.pos[0]+frame.nx*n+frame.tx*s,frame.pos[1]+frame.ny*n+frame.ty*s]}
module.exports={f,pt,shape,line,circle,ellipse,group,mix,add,cubic,smooth,pointsPath,rand,curve,atFrame,offset};
