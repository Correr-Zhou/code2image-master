const fs=require('node:fs');
const {document,render,path:shape}=require('./drawing.cjs');
const {projection}=require('./scene.cjs');
const {forest,perch}=require('./tree.cjs');
const {owl,visitor}=require('./birds.cjs');
const {stock}=require('./print.cjs');
const params=require('./parameters.json');
function artwork(detail=true){
 const {palette:k,branch,visitor:bird}=params,project=projection(params.camera),defs=[];
 defs.push('<linearGradient id="sky" x1="0" y1="0" x2=".27" y2="1"><stop stop-color="'+k.paperTop+'"/><stop offset="1" stop-color="'+k.paperBottom+'"/></linearGradient>');
 let paper=shape('M0 0H960V540H0Z','url(#sky)');
 const setting=forest(project,k,defs,detail)+perch(project,branch,k,defs,detail);
 const actors=owl(project,branch,k,defs,detail,params.print.seed)+visitor(project,bird,k,defs,detail,params.print.seed);
 const surface=detail?stock(defs,params.print):'';
 return document(paper+setting+actors+surface,defs.join(''));
}
if(require.main===module){
 const out=process.argv[2]||'render.png',svg=artwork();
 render(svg,out);
 if(process.argv[3])fs.writeFileSync(process.argv[3],svg);
}
module.exports={artwork};
