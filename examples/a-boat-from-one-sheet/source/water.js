// A few discontinuous water strokes sample the reflection of the actual hull
// across z=0. Plane and incidence stay tied to the viewpoint as it changes.
const d=require('./native'),g=require('./geometry');
function water(cam,ox,oy,scale,bounds){
 const c=g.camera(...cam),mesh=g.boat();
 const project=p=>{const q=c.project(p);return [ox+scale*q[0],oy+scale*q[1]]};
 const [x,y,w,h]=bounds;
 let o='<defs><clipPath id="water-window"><rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'"/></clipPath></defs><g clip-path="url(#water-window)">';
 // Curved, broken ripple arcs cling to the pointed waterline at both ends.
 let rand=37841;
 const r=()=>{rand=(Math.imul(rand,1664525)+1013904223)>>>0;return rand/4294967296;};
 for(let j=0;j<10;j++){
 const a=.83+j*.11,b=.09+j*.052;
 for(const [lo,hi] of [[2.89,4.11],[4.31,5.41],[5.53,6.43],[.31,1.41],[1.63,2.58]]){
 let t0=lo+.07*r(); const tl=hi-.17*r(),p=[];
 for(let i=0;i<25;i++){const t=t0+(tl-t0)*i/24;p.push(project([a*Math.cos(t),b*Math.sin(t),-.045]))}
 o+=d.pathD('M'+d.pts(p).replaceAll(' ',' L'),j%3===0?'#83aaa9':'#579194',j%3===0?.68:.45,'none','opacity="'+(.86-j*.049)+'"');
 }
 }
 const reflected=mesh.faces.map(f=>({...f,pp:f.pts.map(v=>project([v[0],v[1],-.91*v[2]-.075]))}));
 const cols={paper:'#b4cebf',reverse:'#82a6a1',shadow:'#669393'};
 for(let j=0;j<29;j++){
 const yy=oy-12+j*3.75,dx=1.8*Math.sin(.54*j)+.14*j*Math.sin(.82*j),stripe=.9+.65*r();
 const clip='refl'+j;
 o+='<defs><clipPath id="'+clip+'"><path d="M'+(x+3)+' '+yy+' q70 -1 140 0 t140 0 l0 '+stripe+' q-70 1 -140 0 t-140 0z"/></clipPath></defs><g clip-path="url(#'+clip+')" opacity="'+(.65-j*.015)+'"><g transform="translate('+dx+' 0)">';
 for(const face of reflected)o+=d.P(face.pp,cols[face.paint],'none',0);
 o+='</g></g>';
 }
 return o+'</g>';
}
module.exports={water};
