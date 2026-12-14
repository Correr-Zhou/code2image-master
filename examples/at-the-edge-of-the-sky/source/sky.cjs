// A flat astronomical plate. Its major sectors radiate from the civic entrance.
const {path,rect,poly,circle,line,stroke,star,group,ellipse,n}=require('./vector.cjs');

function field(c,sky) {
  const [cx,cy]=sky.origin;
  const [left,edgeY]=sky.fanLeft;
  const boundary=`M${cx} ${cy}L${left} ${edgeY}A${sky.rimRadius} ${sky.rimRadius} 0 0 1 ${1280-left} ${edgeY}Z`;
  const end=deg=>[cx+Math.sin(deg*Math.PI/180)*900,cy-Math.cos(deg*Math.PI/180)*900];
  const angles=[-68,-49,-31,-12,13,31,49,68];
  const inks=[c.sea,c.blue,c.deepBlue,c.night,c.blue,c.deepBlue,c.sea];
  let sectors=rect(0,0,1280,cy,c.night);
  inks.forEach((ink,i)=>sectors+=poly([[cx,cy],end(angles[i]),end(angles[i+1])],ink));
  return {boundary,sectors};
}

function graduatedArc(c,scale) {
  const {middleY,edgeY,divisions}=scale;
  const half=625, bend=edgeY-middleY;
  const Y=x=>middleY+bend*((x-640)/half)**2;
  const curve=offset=>`M15 ${edgeY+offset}Q640 ${2*middleY-edgeY+offset} 1265 ${edgeY+offset}`;
  let s=stroke(curve(-26),c.jade,0.9)+stroke(curve(-17),c.jade,0.9)+stroke(curve(-3),c.jade,.8);
  // The ticks follow the local normal of the boundary parabola.
  for(let i=0;i<=divisions;i++){
    const x=15+2*half*i/divisions, y=Y(x)-3;
    const slope=2*bend*(x-640)/(half*half);
    const length=i%5===0?13.5:5.1;
    const dy=length/Math.hypot(slope,1);
    s+=line(n(x),n(y),n(x+dy*slope),n(y-dy),i%5===0?c.gold:c.jade,i%5===0?1.45:0.85);
  }
  s+=stroke(curve(0),c.gold,3.25);
  s+=poly([[634,middleY-6],[640,middleY-15],[646,middleY-6],[640,middleY+2]],c.cream);
  return group(s,'graduated-sky-arc');
}

function rosette(x,y,r,c) {
  let s=ellipse(0,0,r*.69,r*.69,'none',`stroke="${c.jade}" stroke-width=".7"`);
  s+=line(-r*1.28,0,r*1.28,0,c.gold,.8)+line(0,-r*1.45,0,r*1.45,c.gold,.8);
  s+=`<g transform="rotate(45)">${star(0,0,r*.77,c.gold)}</g>`+star(0,0,r,c.cream);
  return group(s,'principal-star',`translate(${x} ${y})`);
}

function constellations(c) {
  const chain=(pts)=>stroke('M'+pts.map(p=>p.join(' ')).join('L'),c.jade,.77);
  const left=[[277,160],[329,139],[374,162],[426,132],[486,147],[518,189],[453,215]];
  const right=[[893,175],[923,130],[982,143],[1016,122],[1051,154]];
  let s=chain(left)+chain(right);
  let v=0;
  for(const [x,y] of [...left,...right]) {
    if(x===426)continue;
    const r=[1.7,2.8,1.8,2.2,2.1,1.65][v++%6];
    s+=circle(x,y,r*1.5,c.blue)+circle(x,y,r,v%4===0?c.gold:c.cream);
  }
  s+=rosette(426,132,15,c);
  const points=[
    [166,174,3.6],[216,158,1.5],[243,128,1.8],[285,107,2.2],[308,193,3.7],[353,110,4.6],
    [362,183,1.1],[385,90,1.1],[414,219,3],[474,96,1.6],[505,106,2.6],[492,168,.9],
    [544,85,1.1],[558,192,4],[577,137,1.15],[576,239,2],[591,267,3.5],[562,288,1.2],
    [606,88,7],[634,119,1.25],[615,173,2.1],[640,218,5.2],[624,248,1.25],
    [679,152,2.7],[675,106,1.1],[701,91,2.6],[716,218,3.2],[728,248,1.15],
    [774,79,1.1],[814,104,1.3],[841,225,1.1],[801,261,4],[756,291,1.2],
    [846,201,2.6],[866,110,2.5],[889,95,1.2],[922,193,3.4],[946,171,1.5],
    [1027,208,1.2],[1047,176,2.1],[1089,160,5.5],[1123,179,1.35]
  ];
  points.forEach(([x,y,r],i)=>{
    const color=[c.cream,c.jade,c.gold,c.mint][i%4];
    s+=r>2.5?star(x,y,r,color):circle(x,y,r,color);
  });
  return group(s,'sky-marks');
}

function planet(c,p) {
  // A true ellipse wraps behind the disc. Only its near half is repeated in
  // front. Both halves use exactly the same inner and outer ring boundaries.
  const back=ellipse(0,0,66,11,'none',`stroke="${c.gold}" stroke-width="4.4"`);
  const globe=circle(0,0,30,c.orange)+
    '<g clip-path="url(#world-disc)">'+
    path('M-33 -22Q-3 -12 34 -22V-14Q2 -6 -33 -16Z',c.gold)+
    path('M-34 -8Q-1 4 35 -8V-5Q1 8 -34 -3Z',c.copper)+
    path('M-35 4Q2 14 35 4V17Q2 28 -35 17Z',c.copper)+
    path('M-35 20Q3 30 35 19V34H-35Z',c.bronze)+
    stroke('M-34 -14Q0 -3 34 -15',c.cream,.9)+'</g>';
  const near=stroke('M-66 0A66 11 0 0 0 66 0',c.ink,6.6)+
    stroke('M-66 0A66 11 0 0 0 66 0',c.cream,3.8);
  return '<defs><clipPath id="world-disc"><circle r="30"/></clipPath></defs>'+
    group(back+globe+near,'ringed-world',`translate(${p.x} ${p.y}) rotate(${p.tilt}) scale(${n(p.radius/30)})`);
}

function chart(c,sky) {
  const {boundary,sectors}=field(c,sky);
  // Two separated runs of fine meridians support the broader planar bands.
  let grid=stroke('M150 250Q440 128 605 -25',c.slate,.8)+
    stroke('M251 305Q487 188 650 -31',c.slate,.7)+
    stroke('M641 -33Q851 123 1105 249',c.slate,.8)+
    stroke('M724 -35Q927 112 1185 207',c.slate,.7);
  grid=group(grid,'projection-lines');
  return `<defs><clipPath id="sky-aperture"><path d="${boundary}"/></clipPath></defs><g id="sky-chart" clip-path="url(#sky-aperture)">${sectors}${grid}${graduatedArc(c,sky.outerScale)}${constellations(c)}${planet(c,sky.planet)}</g>`;
}
module.exports={chart};
