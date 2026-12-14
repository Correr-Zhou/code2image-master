// x runs bow to stern, y away from the reader, z vertically upward.
const rad=d=>d*Math.PI/180;
const plus=(a,b)=>a.map((v,i)=>v+b[i]), sub=(a,b)=>a.map((v,i)=>v-b[i]);
const mul=(a,s)=>a.map(x=>x*s), dot=(a,b)=>a.reduce((v,k,i)=>v+k*b[i],0);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const norm=a=>mul(a,1/Math.sqrt(dot(a,a)));
function camera(az,el){
 const a=rad(az),e=rad(el),ca=Math.cos(a),sa=Math.sin(a),ce=Math.cos(e),se=Math.sin(e);
 const u=[ca,sa,0],v=[-sa*se,ca*se,ce],eye=[sa*ce,-ca*ce,se];
 return {eye, project:p=>[dot(p,u),-dot(p,v),dot(p,eye)]};
}
const area=p=>Math.abs(p.reduce((s,a,i)=>s+a[0]*p[(i+1)%p.length][1]-a[1]*p[(i+1)%p.length][0],0)/2);
const rotX=(p,angle)=>{const c=Math.cos(rad(angle)),s=Math.sin(rad(angle));return [p[0],p[1]*c-p[2]*s,p[1]*s+p[2]*c]};
const lerp=(a,b,t)=>plus(mul(a,1-t),mul(b,t));
function pocket(b=.55,tilt=-85){
 const h=Math.sqrt(1-b*b),l=-b*b/h,a=Math.sqrt(h*h-l*l);
 const rim=[[-a,0,l],[0,b,0],[a,0,l],[0,-b,0]].map(p=>rotX(p,tilt)),top=rotX([0,0,h],tilt);
 const faces=rim.map((p,i)=>({id:'pocket'+i,pts:[p,rim[(i+1)%4],top],paint:i%2?'shadow':'reverse'}));
 return {rim,top,faces};
}
function boat(){
 const L=[-1.3,0,.62],R=[1.3,0,.62],F=[0,-.41,.25],B=[0,.41,.25],K1=[-.74,0,0],K2=[.74,0,0],K=[0,0,-.035];
 const SL=[-.64,0,.07],SR=[.64,0,.07],SF=[0,-.29,.08],SB=[0,.29,.08],T=[0,0,.91];
 const face=(id,pts,paint)=>({id,pts,paint});
 return {rim:[L,B,R,F],top:T,faces:[
 face('farLeft',[L,B,K,K1],'shadow'), face('farRight',[B,R,K2,K],'reverse'),
 face('peakBackL',[SL,SB,T],'reverse'),face('peakBackR',[SB,SR,T],'shadow'),
 face('peakLeft',[SF,SL,T],'paper'),face('peakRight',[SR,SF,T],'reverse'),
 face('nearLeft',[L,K1,K,F],'paper'),face('nearRight',[F,K,K2,R],'paper')]};
}
module.exports={rad,sub,cross,norm,dot,mul,lerp,area,camera,pocket,boat,rotX};
