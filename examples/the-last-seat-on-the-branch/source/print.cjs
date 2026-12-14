const {path:P,random,number:f,group}=require('./drawing.cjs');
function stock(defs,params){
 const rnd=random(params.seed),w=151,h=127;
 // A laid-paper grain. Compound paths keep thousands of minute fibre edges editable.
 const batches=[[],[],[],[]];
 for(let i=0;i<3900;i++){
  const x=w*rnd(),y=h*rnd(),width=.09+.47*rnd()**1.6,height=width*(.21+rnd()*.76);
  batches[i%4].push('M'+f(x)+' '+f(y)+'l'+f(width*.67)+' '+f(-height)+' '+f(width*.88)+' '+f(height*.65)+' '+f(-width*.52)+' '+f(height*1.23)+'Z');
 }
 let grains='';
 for(let i=0;i<4;i++)grains+=P(batches[i].join(''),i%2?'#fff9df':'#403046','opacity="'+(params.grain*[.17,.35,.13,.25][i])+'"');
 defs.push('<pattern id="paper-grain" patternUnits="userSpaceOnUse" width="'+w+'" height="'+h+'">'+grains+'</pattern>');
 const fibres=[];for(let i=0;i<60;i++){
  let x=w*rnd(),y=h*rnd(),l=.4+2.1*rnd();
  fibres.push('M'+f(x)+' '+f(y)+'q'+f(l*.6)+' -.28 '+f(l)+' -.02q'+f(-l*.53)+' .16 '+f(-l)+' .02Z');
 }
 defs.push('<pattern id="fibres" patternUnits="userSpaceOnUse" width="'+w+'" height="'+h+'">'+P(fibres.join(''),'#685D60','opacity="'+(.13*params.grain)+'"')+'</pattern>');
 return group(P('M0 0H960V540H0Z','url(#paper-grain)')+P('M0 0H960V540H0Z','url(#fibres)'),'id="stock-and-ink-grain" pointer-events="none"');
}
// A denser, uneven roll of ink at the edge of one colour plate.
function flecks(seed,n,makePoint,col,opacity){
 const rng=random(seed),ds=[];
 for(let i=0;i<n;i++){
  const p=makePoint(rng);if(!p)continue;
  const [x,y,r]=p,dx=r*(.5+rng()),dy=r*(.55+rng());
  ds.push('M'+f(x)+' '+f(y)+'l'+f(dx*.88)+' '+f(-dy*.37)+' '+f(dx*.33)+' '+f(dy*.85)+' '+f(-dx*.81)+' '+f(dy*.42)+'Z');
 }
 return P(ds.join(''),col,'opacity="'+opacity+'"');
}
module.exports={stock,flecks};
