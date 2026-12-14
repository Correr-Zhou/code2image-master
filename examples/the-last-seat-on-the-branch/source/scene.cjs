// Orthographic construction. World Y points down. Z points toward the reader.
const {group,pointList}=require('./drawing.cjs');
function projection([yaw,pitch,scale,panX,panY]){
 const rad=Math.PI/180;
 const ca=Math.cos(yaw*rad),sa=Math.sin(yaw*rad),cb=Math.cos(pitch*rad),sb=Math.sin(pitch*rad);
 return ([X,Y,Z])=>{let x=X-480,y=Y-270;return [480+panX+scale*(ca*x-sa*Z),270+panY+scale*(cb*y+sb*(sa*x+ca*Z))]};
}
function plane(project,origin,content,u=[1,0,0],v=[0,1,0],name=''){
 const [x,y]=project(origin),pt=axis=>project(origin.map((n,i)=>n+axis[i]));
 const [ux,uy]=pt(u),[vx,vy]=pt(v);
 const m=[ux-x,uy-y,vx-x,vy-y,x,y].map(n=>Number(n.toFixed(7))).join(' ');
 return group(content,(name?'id="'+name+'" ':'')+'transform="matrix('+m+')"');
}
function branchCenter(t,g){
 const x=g.root+(g.tip-g.root)*t, q=(g.owl-g.root)/(g.tip-g.root);
 const bend=t<q?t*t*(3*q-t)/(2*q**3):(3*t-q)/(2*q);
 return [x,303+132*Math.sin(Math.PI*(t-.12))+.032*x+g.load*bend,-10+48*Math.sin(t*Math.PI*1.5)];
}
function surface(t,phi,g){
 const c=branchCenter(t,g),r=52*(1-t)**.77+1.3;
 return [c[0],c[1]-r*Math.cos(phi),c[2]+r*Math.sin(phi)];
}
function barkAt(x,phi,g){return surface((x-g.root)/(g.tip-g.root),phi,g)}
function barkOutline(project,g){
 const outer=[],inner=[];
 for(let j=0;j<=160;j++){
  const t=j/160,pre=project(branchCenter(Math.max(0,t-.001),g)),post=project(branchCenter(Math.min(1,t+.001),g));
  const dx=post[0]-pre[0],dy=post[1]-pre[1];
  const ring=Array.from({length:96},(_,i)=>project(surface(t,i*Math.PI/48,g)));
  const heights=ring.map(([x,y])=>dx*y-dy*x);
  outer.push(ring[heights.indexOf(Math.min(...heights))]);inner.push(ring[heights.indexOf(Math.max(...heights))]);
 }
 return 'M'+pointList(outer)+' L'+pointList(inner.reverse())+'Z';
}
function barkLine(project,g,start,end,angle,count=74){
 const pts=Array.from({length:count},(_,i)=>{const u=i/(count-1);return project(surface(start+(end-start)*u,angle(u),g))});
 return 'M'+pointList(pts);
}
module.exports={projection,plane,branchCenter,surface,barkAt,barkOutline,barkLine};
