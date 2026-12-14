// A frontal elevation in discrete inks. The lobby glazing, door hardware
// and sky chart all echo the verticals and low crossbars of the inscriptions.
const {rect,line,path,group,stroke,circle,poly,n}=require('./vector.cjs');
function mirror(markup) {
  return markup+`<g transform="translate(1280 0) scale(-1 1)">${markup}</g>`;
}
function arch(x,cy,r,bottom,fill) {
  return path(`M${x-r} ${bottom}V${cy}a${r} ${r} 0 0 1 ${r*2} 0V${bottom}Z`,fill);
}
function blockWindow(x,y,w,bottom,c) {
  const h=bottom-y;
  return rect(x-1.8,y-2.5,w+3.6,h+3.5,c.paleMint)+rect(x,y,w,h,c.ink)+
    rect(x+1.8,y+1.6,w-3.6,6.3,c.jade)+rect(x+2,y+11,w-4,h-14,c.blue)+
    line(x+w/2,y+8,x+w/2,bottom-2,c.slate,.9)+
    rect(x-2.7,bottom+1,w+5.4,2,c.slate);
}
function pylon(c) {
  // Slender bronze and opal inlays, rising in three stages above the gallery.
  let s=rect(331,350,72,140,c.slate)+rect(337,354,60,135,c.jade)+
    rect(345,338,44,151,c.slate)+rect(350,331,34,156,c.paleMint);
  for(const [x,top,bottom] of [[355,356,480],[362,347,482],[370,347,482],[377,356,480]]) {
    s+=rect(x,top,2.5,bottom-top,c.slate);
  }
  s+=path('M353 344V336H359V329H363V322H371V329H375V336H381V344Z',c.ink);
  s+=path('M356 341V337H361V331H366V324H368V331H373V337H378V341Z',c.gold)+
    line(367,325,367,339,c.cream,1.6)+rect(349,342,36,2.4,c.bronze);
  s+=rect(332,482,70,8,c.slate)+rect(336,482,62,1.7,c.mint);
  return s;
}
function wing(c) {
  let s=path('M64 490V429H92V415H174V405H265V393H331V350H348V331H386V350H403V403H491V490Z',c.jade);
  s+=path('M64 429H176V416H265V402H331V411H272V426H181V439H64Z',c.paleMint);
  s+=path('M64 439H181V426H272V411H331V414H275V429H184V442H64Z',c.slate);
  for(const [start,top,count,step] of [[87,451,4,24],[195,438,3,23],[276,425,2,23]]) {
    for(let i=0;i<count;i++)s+=blockWindow(start+step*i,top,13,478,c);
  }
  s+=rect(66,484,265,3,c.slate)+rect(67,433,101,1,c.jade)+
    rect(184,420,76,1,c.jade)+rect(274,405,54,1,c.jade);
  for(let i=0;i<3;i++)s+=blockWindow(414+i*24,428,10,478,c);
  return s+pylon(c);
}
function doorBank(c) {
  let s=rect(576,425,128,61,c.ink);
  for(let i=0;i<3;i++){
    const x=579+i*42;
    s+=rect(x,428,38,56,c.bronze)+rect(x+1.6,429.6,34.8,53,c.ink);
    for(let j=0;j<2;j++){
      const a=x+3+j*17;
      s+=rect(a,431,15.2,41,c.cream)+rect(a,474,15.2,7,c.jade);
      s+=poly([[a,443],[a+15.2,431.5],[a+15.2,437],[a,449]],c.paleMint);
      s+=rect(a+(j?1.2:11.6),459,2.1,9,c.bronze);
    }
  }
  s+=rect(574.5,423,131,4.4,c.ink)+rect(577,424.1,126,1,c.gold);
  return s;
}
function archRings(c) {
  const cx=640,cy=428;
  const polar=(r,a)=>[cx+Math.cos(a)*r,cy-Math.sin(a)*r];
  let s='';
  for(const [r,color] of [[109,c.paleMint],[106,c.slate],[96,c.ink],[92,c.blue],[86,c.night],[82,c.gold],[76,c.bronze],[74,c.ink],[65,c.mint]]) s+=arch(cx,cy,r,486,color);
  for(let i=0;i<=14;i++){
    const a=i*Math.PI/14;
    const [x1,y1]=polar(96,a),[x2,y2]=polar(105.5,a);
    s+=line(n(x1),n(y1),n(x2),n(y2),c.jade,i%2===0?1.5:.8);
  }
  const fanCenter=[640,424];
  s+=path('M575 424A65 65 0 0 1 705 424Z',c.paleMint);
  for(let i=0;i<8;i++){
    const pos=a=>[640+65*Math.cos(a),424-65*Math.sin(a)];
    if(i%2===1)s+=poly([fanCenter,pos(i*Math.PI/8),pos((i+1)*Math.PI/8)],c.mint);
  }
  for(let i=1;i<8;i++){
    const a=i*Math.PI/8;
    s+=line(640,424,n(640+65*Math.cos(a)),n(424-65*Math.sin(a)),c.ink,i===4?2.7:1.6);
  }
  s+=stroke('M602 424a38 38 0 0 1 76 0',c.slate,1.8)+path('M626 424a14 14 0 0 1 28 0Z',c.gold);
  s+=doorBank(c);
  // The crown wedge locks the three outer arch bands together.
  s+=poly([[634,320],[646,320],[644,338],[636,338]],c.gold)+
    line(640,322,640,336,c.bronze,1);
  return s;
}
function elevation(c) {
  let s=mirror(wing(c));
  s+=path('M425 490V388H454V368H488V348H533V319H555V300H725V319H747V348H792V368H826V388H855V490Z',c.jade);
  s+=path('M438 490V396H469V376H506V356H553V326H727V356H774V376H811V396H842V490Z',c.mint);
  const crown=stroke('M426 391H458V372H493V352H539V322H559V304H638',c.paleMint,2.2);
  s+=mirror(crown);
  let fins='';
  for(let i=0;i<4;i++){
    const x=455+i*20,y=409-i*7;
    fins+=rect(x,y,8,485-y,c.slate)+rect(x,y,2,484-y,c.paleMint)+rect(x+3,y+4,2,480-y,c.jade);
    fins+=rect(x-1,y-2,11,3,c.paleMint);
  }
  s+=mirror(fins)+archRings(c);
  let wings='';
  for(let i=0;i<3;i++)wings+=rect(579+i*6,309+i*3,47-i*6,1.5,i===0?c.ink:c.slate);
  s+=mirror(wings)+poly([[632,311],[640,305],[648,311],[640,317]],c.gold);
  for(let i=0;i<4;i++)s+=rect(552-i*17,485+i*4,176+34*i,4,i%2?c.slate:c.stock);
  return group(s,'public-hall');
}
module.exports={elevation};
