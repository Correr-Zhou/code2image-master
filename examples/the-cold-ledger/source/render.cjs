const path = require('node:path');
const {text,rect,line,curve,group,render,xml} = require('./vector.cjs');
const {reconcile,sterling} = require('./bridge.cjs');
const {orchardMark} = require('./fruit.cjs');
const a = require('./accounts.json');
const p = require('./design.json');
const rows = reconcile(a);
if (a.currency !== 'GBP' || a.unit !== 'thousands') throw new Error('This edition uses £ thousands.');
const { ink, ground, rule, highlight, secondaryGain } = p;
const artWidth=1280, artHeight=720;
const limit=Math.max(20, Math.ceil(Math.max(...rows.flatMap(r=>[Math.abs(r.from),Math.abs(r.to)]))/20)*20);
const zero=(p.plotRight+p.plotLeft)/2;
const scale=(p.plotRight-p.plotLeft)/(2*limit);
const X=value=>zero+value*scale;
const Y=index=>p.firstRow+index*p.rowStep;
const last=rows.length-1;
const crossing=rows.findIndex(r=>r.kind==='driver' && r.from<0 && r.to>0);
const amountStyle={bold:true,anchor:'end'};
const metadata={bold:true,tracking:1.45};

function masthead() {
  let s=text(42,32,14.5,a.organisation.toUpperCase(),ink,metadata);
  s+=text(1238,32,14.5,a.period.toUpperCase(),ink,{...metadata,anchor:'end'});
  s+=line(42,45.5,1238,45.5,ink,1.25);
  s+=text(38,139,105,a.title,ink,{display:true,bold:true,italic:true,tracking:-4});
  s+=orchardMark(p);
  s+=line(42,168,1238,168,ink,2);
  return group('masthead',s);
}

function chartHead() {
  let s=text(42,205,24,a.metric,ink,{bold:true});
  s+=text(347,205,17,'£ thousands',ink,{anchor:'end'});
  // The threshold and the signed, sparse ticks share the data scale.
  for (const value of [-limit,-limit/2,limit/2,limit]) {
    const x=X(value), label=(value<0?'−':'+')+Math.abs(value);
    s+=text(x,203,13.2,label,ink,{anchor:'middle'});
    s+=line(x,210,x,216,ink,.8);
  }
  s+=text(zero,203,14,'£0  /  BREAK-EVEN',ink,{bold:true,anchor:'middle',tracking:.65});
  s+=line(zero,211,zero,Y(last)+22,ink,1.7);
  return group('scale-and-metric',s);
}

function bridge() {
  let structure='', marks='', labels='';
  rows.forEach((r,i)=>{
    const cy=Y(i),isCross=i===crossing, isTotal=r.kind==='total';
    const h=isCross?33:isTotal?27:19, left=Math.min(X(r.from),X(r.to)),w=Math.abs(X(r.from)-X(r.to));
    if(i<last) structure+=line(X(r.to),cy,X(r.to),Y(i+1),ink,1.25,{'stroke-dasharray':'2.6 3.2'});
    structure+=line(42,cy+p.rowStep/2,1238,cy+p.rowStep/2,i===last?ink:rule,i===last?1.4:.65);
    if(i===last) structure+=line(42,cy+p.rowStep/2+3,1238,cy+p.rowStep/2+3,ink,.7);
    let body;
    if(!isTotal && r.amount<0){
      body=rect(left,cy-h/2,w,h,'url(#cost-cut)',{stroke:ink,'stroke-width':1.4});
    } else {
      body=rect(left,cy-h/2,w,h,isCross?highlight:isTotal?ink:secondaryGain);
    }
    marks+=group('span-'+i,body);
    labels+=text(42,cy+7,21.5,r.name,ink,{bold:isTotal||isCross});
    labels+=text(347,cy+7,24.5,sterling(r.amount),ink,amountStyle);
    if(isCross){
      const onLeft=X(r.to)>1050, tx=X(r.to)+(onLeft?-12:14);
      labels+=text(tx,cy+7,22,sterling(r.to)+' above zero',ink,{bold:true,anchor:onLeft?'end':'start'});
    }
  });
  return group('ledger-row-rules-and-connectors',structure)+group('waterfall-marks',marks)+group('direct-labels',labels);
}

function foot() {
  const difference=a.actual-a.budget;
  let s=text(42,666,14,a.illustrative?'ILLUSTRATIVE FIGURES':'REPORTED FIGURES',ink,{bold:true,tracking:1.3});
  const comparison=difference>=0?'improvement':'shortfall';
  s+=text(1238,667,23,sterling(Math.abs(difference),false)+' '+comparison+' against budget',ink,{display:true,italic:true,anchor:'end'});
  return group('closing-comparison-and-status',s);
}
const defs='<defs><pattern id="cost-cut" width="7" height="7" patternUnits="userSpaceOnUse">'+rect(0,0,7,7,ground)+curve('M-2 2L2 -2 M0 7L7 0 M5 9L9 5','none',{stroke:ink,'stroke-width':1.1})+'</pattern></defs>';
const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="${p.canvasWidth}" height="${p.canvasHeight}" viewBox="0 0 ${artWidth} ${artHeight}">\n<title>${xml(a.title)}</title>\n`+
  defs+rect(0,0,artWidth,artHeight,ground)+masthead()+chartHead()+bridge()+foot()+'\n</svg>\n';
render(svg,path.resolve(process.argv[2]||'final'),p.canvasWidth);
