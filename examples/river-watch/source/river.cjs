// Original flat bank contours for the masthead. Distance is measured to two
// meeting centre-lines. Each contour follows a level of the same bank field.
const { dline, drawPath, rect, group } = require('./graphics.cjs');

function riverHeader(x, width, height) {
  const step = 3, w = Math.ceil(width/step)*step, h = Math.ceil(height/step)*step;
  const main = [], creek = [];
  function centre(u) {
    return height*(.49 + .29*Math.sin(2.8*Math.PI*u-.46) - .15*Math.sin(4.6*Math.PI*u+.45)) + 13*(u-.5);
  }
  const joinX = .58*w, joinY = centre(.58);
  for(let i=-14;i<=114;i++) {
    const u=i/100;
    main.push([w*u,centre(u),11+3.5*Math.cos(u*5.2)+2.2*Math.sin(u*15)]);
  }
  for(let i=-12;i<=72;i++) {
    const u=i/72;
    creek.push([joinX-115*(1-u)+13*Math.sin(5*u)*(1-u),-26+(joinY+26)*u,
      3.5+2.2*u]);
  }
  function shoreDistance(px,py,pts) {
    let nearest=Infinity;
    for(let j=1;j<pts.length;j++) {
      const [ax,ay,ar]=pts[j-1], [bx,by,br]=pts[j], dx=bx-ax, dy=by-ay;
      const t=Math.min(1,Math.max(0,((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy)));
      const ex=px-(ax+t*dx),ey=py-(ay+t*dy);
      nearest=Math.min(nearest,Math.sqrt(ex*ex+ey*ey)-(ar+t*(br-ar)));
    }
    return nearest;
  }
  function field(px,py) {
    const a=shoreDistance(px,py,main), b=shoreDistance(px,py,creek);
    const k=10, blend=Math.max(k-Math.abs(a-b),0)/k;
    const distance=Math.min(a,b)-blend*blend*k*.25;
    const undulation=Math.sin(px/27+py/41)+.4*Math.sin(px/17-py/19);
    return distance+Math.min(1,Math.abs(distance)/25)*undulation*2.2;
  }
  const values=[];
  for(let j=0;j<=h/step;j++){
    values[j]=[];
    for(let i=0;i<=w/step;i++)values[j][i]=field(i*step,j*step);
  }
  function isoline(level) {
    let parts=[];
    for(let j=0;j<h/step;j++)for(let i=0;i<w/step;i++){
      const cell=[[i,j],[i+1,j],[i+1,j+1],[i,j+1]];
      const cuts=[];
      for(let e=0;e<4;e++){
        const [ax,ay]=cell[e],[bx,by]=cell[(e+1)%4];
        const a=values[ay][ax],b=values[by][bx];
        if((a<level)===(b<level))continue;
        const t=(level-a)/(b-a);
        cuts.push([x+(ax+(bx-ax)*t)*step,(ay+(by-ay)*t)*step]);
      }
      for(let n=0;n+1<cuts.length;n+=2)parts.push(dline([cuts[n],cuts[n+1]]));
    }
    return parts.join(' ');
  }
  const tones={bank:'#95B7A7',terrace:'#6C9082',fine:'#4F746B',water:'#486E68'};
  const levels=[-8,-4.7,0,3.5,7.5,12,17.5,24,31,38.5,47,56,66,77,89];
  let strokes='';
  for(const [i,v] of levels.entries()){
    const color=v<0?tones.water:v===0?tones.bank:i%4===0?tones.terrace:tones.fine;
    strokes+=drawPath(isoline(v),color,v===0?1.25:.76);
  }
  const mask='<defs><linearGradient id="bank-edge"><stop stop-color="black"/><stop offset=".09" stop-color="white"/><stop offset=".90" stop-color="white"/><stop offset="1" stop-color="black"/></linearGradient><mask id="river-cut">'+rect(x,0,w,height,'url(#bank-edge)')+'</mask></defs>';
  return mask+group('river-contours',strokes,'mask="url(#river-cut)"');
}
module.exports={riverHeader};
