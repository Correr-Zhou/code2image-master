const {pt,f,shape,line,circle,ellipse,group,smooth,pointsPath,rand}=require('./geometry.cjs');
const {letters,caption}=require('./lettering.cjs');
const {blossom}=require('./blossom.cjs');
const {drawing}=require('./cactus.cjs');
const bayRim='M-26 286C132 -7 516 2 867 55C1054 83 1191 38 1310 -30';
const spandrel='M-26 274C132 -19 516 -9 867 44C1054 72 1191 27 1310 -41V-70H-26Z';
const disc='M947 306C1032 390 1163 457 1300 451L1300 99C1219 67 1149 76 1094 101C1006 139 938 233 947 306Z';
function defs(c){
 return `<defs>
 <linearGradient id="ground-print" x2=".85" y2=".9"><stop stop-color="#41635f"/><stop offset=".47" stop-color="${c.ground}"/><stop offset="1" stop-color="#284847"/></linearGradient>
 <linearGradient id="night-print" x1="0" y1=".5" x2="1" y2=".3"><stop stop-color="${c.night}"/><stop offset=".56" stop-color="#2c2b3e"/><stop offset="1" stop-color="#51404b"/></linearGradient>
 <linearGradient id="copper-print" x1=".1" y1="1" x2=".8" y2="0"><stop stop-color="#ba7c6b"/><stop offset=".62" stop-color="${c.copper}"/><stop offset="1" stop-color="#93646a"/></linearGradient>
 <clipPath id="printing-area"><path d="M16 16H1264V704H16Z"/></clipPath>
 <clipPath id="sun-mask"><path d="${disc}"/></clipPath>
 <clipPath id="spandrel"><path d="${spandrel}"/></clipPath>
 </defs>`;
}
function star(x,y,r,c) {
 const d='M0 '+f(-r)+'Q.9 -1.3 '+f(r*.75)+' 0Q1.1 .9 0 '+f(r)+'Q-1.3 1 '+f(-r*.75)+' 0Q-1 -.9 0 '+f(-r)+'Z';
 return group(shape(d,c),'translate('+x+' '+y+')');
}
function sunset(c,seed){
 const randv=rand(seed),x=1205,y=264;
 let v=shape(disc,'url(#copper-print)');
 let field='';
 // Fanned rays are laid out in the same copper plate and end on its mask.
 for(let i=0;i<140;i++){
  const a=i*Math.PI/70,r=125+Math.sin(i*.18)*8,rr=305;
  const at=(rr,tw=0)=>pt([x+Math.cos(a+tw)*rr,y+Math.sin(a+tw)*rr]);
  field+=line('M'+at(r)+'Q'+at((r+rr)*.5,.018)+' '+at(rr,.07),'#d3a083',i%7===0?1.42:.55,'opacity=".73"');
 }
 for(const r of [121,126,142,144.1,192,201,202.6,235,242,250])field+=circle(x,y,r,'none',`stroke="#cda083" stroke-width="${r===201?1.65:.78}"`);
 for(let i=0;i<165;i++){
  const a=i/165*2*Math.PI,r=150,x0=x+Math.cos(a)*r,y0=y+Math.sin(a)*r;
  field+=circle(x0,y0,i%5===0?1.5:.65,'#dfaf8e');
 }
 for(let i=0;i<220;i++){
   const sx=950+randv()*350,sy=77+randv()*386;
   if(Math.hypot(sx-x,sy-y)<119) field+=circle(sx,sy,.37+randv()*.9,'#ddb18f','opacity=".6"');
 }
 v+='<g clip-path="url(#sun-mask)">'+field+'</g>';
 v+=line('M951 263C974 184 1056 97 1149 78C1210 64 1266 72 1298 85',c.gold,1.25);
 return v;
}
function spandrels(c){
 let s=shape(spandrel,c.arch);
 let ribs='';
 for(let i=0;i<17;i++){
  const d=i*8;
  ribs+=line('M-60 '+f(272-d*.89)+'C'+f(70-d*.3)+' '+f(16-d)+' '+f(216-d*.4)+' '+f(-68+d*.23)+' '+f(456-d*.2)+' -65','#9fa588',i%4===0?1.1:.6);
 }
 for(let i=0;i<12;i++){
  const x=941+i*7;
  ribs+=line('M'+x+' -20Q'+(x+89)+' '+(16+i*2)+' '+(x+182)+' -18','#a0a38b',.65);
 }
 s+='<g clip-path="url(#spandrel)">'+ribs+'</g>';
 s+=line(bayRim,c.gold,1.45);
 s+=line('M-26 291C133 -2 516 7 867 60C1055 88 1192 43 1310 -25','#786758',.72);
 return s;
}
function sky(c,seed){
 let v='';
 // One small waning crescent. Star sizes thin out around the headline.
 v+=shape('M691 95C677 96 668 109 673 121C676 128 683 133 693 132C683 128 681 122 681 115C681 107 684 100 691 95Z',c.gold);
 v+=star(703,102,3,c.paper)+circle(710,119,1.25,c.gold);
 const stars=[[63,224,2.3],[118,104,2.1],[158,86,2.5],[206,68,3.5],[254,80,2.3],[436,70,2.4],[531,78,3.3],[594,95,2.4],[651,145,3.2],[721,176,3.8],[698,211,1.8],[636,237,1.9],[757,113,2.7],[805,85,2.6],[66,346,1.8],[70,405,2.4],[128,438,2.2],[239,466,2.4],[382,454,2.9],[472,479,1.8],[569,435,2.5],[687,406,2.4],[754,348,3.2],[1194,80,3.8],[1240,50,2.5]];
 const random=rand(seed+3);
 for(const [x,y,r] of stars){
  v+=star(x,y,r,'#c9a47d');
  if(r>2.4) v+=circle(x+5+random()*6,y-3+random()*6,.75,'#ab9181');
 }
 return v;
}
function tide(c){
 // Tangent boundary strokes carry the lower fork's movement into the outer margin.
 let s='';
 const ds=[
 'M656 481C761 458 788 464 843 503C958 585 1057 637 1279 562',
 'M653 488C764 461 780 476 840 515C966 598 1058 647 1279 575',
 'M745 481C847 482 929 672 1279 589',
 'M801 504C927 592 960 701 1279 601',
 'M913 599C1010 688 1165 684 1279 636'];
 ds.forEach((d,i)=>s+=line(d,i===0?'#9b9f7f':'#57756a',i===0?1.2:.85));
 s+=shape('M847 530C968 610 1037 663 1245 624C1065 674 972 627 847 530Z','#44685d');
 return s;
}
function border(c){
 let s=shape('M9 9H1271V711H9Z','none',c.gold,1.3)+shape('M15 15H1265V705H15Z','none','#cdad82',1.7);
 s+=shape('M22 49Q22 24 50 22H1230Q1259 24 1258 49V670Q1258 696 1230 698H50Q22 696 22 670Z','none','#baa282',.85);
 // Engraved corners echo a cactus areole with a fan of three bracts.
 const corner=shape('M0 0H47C22 1 13 7 6 21C2 27 1 37 0 47Z',c.ink)+
 shape('M2 2H33C19 3 14 7 9 12Q14 4 2 2Z',c.gold)+
 shape('M3 4Q17 5 18 8Q13 12 5 17Q8 11 3 4Z','#a5ab82',c.ink,.7)+
 line('M1 33Q3 13 13 5',c.gold,1.1)+circle(5,5,1.55,c.paper);
 for(const [x,y,a] of [[16,16,0],[1264,16,90],[1264,704,180],[16,704,270]])
  s+=group(corner,'translate('+x+' '+y+') rotate('+a+')');
 return s;
}
function typePanel(cfg){
 const c=cfg.colors;
 let s=letters(cfg.titleFirst,101,174,103,37,c.gold,6);
 s+=letters(cfg.titleSecond,226,120,390,125,c.paper,4)+letters(cfg.titleThird,93,270,590,127,c.paper,3);
 const sprig=shape('M-43 0C-29 .5 -16 -7 -3 -1Q-17 -3 -29 0Q-16 -2 -3 0Q-20 4 -43 0Z',c.gold)+shape('M-2 0Q-1 -3 0 -4Q1 -3 2 0Q1 2 0 3Z',c.gold);
 s+=group(sprig,'translate(152 153)')+group(sprig,'translate(152 153) scale(-1 1)');
 s+=line('M121 230Q150 235 181 230',c.gold,.9)+circle(151,235,1.1,c.gold);
 return group(s,'translate(360 285) scale('+cfg.headlineScale+') translate(-360 -285)','headline');
}
function information(cfg){
 const c=cfg.colors;
 let s=caption(cfg.exhibition,341,588,18,2.35,c.paper);
 s+=caption(cfg.date,341,641,18.5,3.15,'#e1b889');
 function terminal(x,facing){
  return group(line('M0 0H87',c.gold,.85)+shape('M88 0l7 -2.65l7 2.65l-7 2.65Z',c.gold)+circle(106,0,1.3,c.gold),'translate('+x+' 635) scale('+facing+' 1)');
 }
 s+=terminal(81,1)+terminal(601,-1);
 return group(s,'','exhibition-details');
}
function svg(cfg){
 const c=cfg.colors,plant=drawing(cfg);
 let ground=shape('M0 0H1280V720H0Z','url(#ground-print)');
 const bay=pointsPath(plant.main)+'C1108 355 1232 371 1300 302V-6H-35Z';
 ground+=shape(bay,'url(#night-print)')+spandrels(c)+sky(c,cfg.seed)+sunset(c,cfg.seed)+tide(c);
 let image=group(ground,'','sky-and-opening')+group(plant.under,'','secondary-arm-and-fruit')+group(plant.top,'','flowering-arm');
 const at=plant.main.at(-1);
 image+=group(blossom(cfg),`translate(${f(at[0])} ${f(at[1]-14)}) scale(${cfg.blossomScale})`,'night-flower');
 image+=typePanel(cfg)+information(cfg);
 return `<svg xmlns="http://www.w3.org/2000/svg" width="${cfg.width}" height="${cfg.height}" viewBox="0 0 1280 720"><title>The Night Orchard</title><desc>Letterpress-style exhibition poster with a dragon-fruit cactus bearing an open nocturnal blossom and ripening fruit.</desc>${defs(c)}${shape('M0 0H1280V720H0Z','#353b3c')}<g clip-path="url(#printing-area)">${image}</g>${group(border(c),'','plate-border')}</svg>`;
}
module.exports={svg};
