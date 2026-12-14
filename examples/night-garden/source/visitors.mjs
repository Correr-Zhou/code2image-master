import {path as p,place,group,stroke as l,ellipse as e,reserve,transform,fill,anchor,coord} from './shapes.mjs';
const fore='M19 -10 C32 -39 52 -86 89 -110 Q108 -122 145 -137 Q147 -124 140 -112 C139 -105 142 -108 137 -99 Q133 -94 135 -89 Q134 -81 124 -72 Q127 -67 120 -58 Q113 -49 107 -48 Q108 -40 100 -35 Q83 -17 49 -7Z';
const hind='M29 -6 Q58 -27 98 -36 Q133 -43 171 -51 Q164 -41 159 -34 Q162 -30 156 -23 Q149 -16 143 -16 Q143 -9 135 -5 Q126 0 120 -1 Q115 7 106 6 Q98 14 90 11 C73 16 54 11 42 7Z';
function hawkmoth(detail){
  let wings=p(hind)+reserve(p('M50 1 Q106 -32 156 -44 Q116 -25 69 -2Z'))+p(fore);
  wings+=reserve(p('M35 -21 Q76 -102 133 -128 Q83 -94 47 -29Z M51 -18 Q100 -61 124 -99 Q113 -58 51 -18Z'));
  if(detail){
    const clipped=(id,outline,marks)=>`<defs><clipPath id="${id}"><path d="${outline}"/></clipPath></defs><g clip-path="url(#${id})">${marks}</g>`;
    let hindMarks=fill('url(#open-screen)',p('M91 -38 Q122 -46 172 -53 L158 -34 C131 -39 111 -15 104 9 L75 18 Q102 -11 91 -38Z'));
    hindMarks+=reserve(p('M75 6 Q109 -25 144 -32 Q108 -16 91 3Z M108 11 Q123 -2 136 -4 Q117 7 108 11Z M103 -28 Q122 -37 138 -40 Q119 -31 103 -28Z'));
    hindMarks+=reserve(e(134,-19,11,5.5,-24))+e(136,-19,6.3,3.3,-24)+reserve(e(137.8,-20.7,1.4,1,-27));
    for(let j=0;j<7;j++){
      const x=76+j*9,y=9-Math.pow(j/6,1.5)*29;
      hindMarks+=reserve(e(x,y,2.1,1.1,-32));
    }
    wings=p(hind)+clipped('hindwing-contour',hind,hindMarks)+p(fore);
    // Bands of reserved paper flare towards the apex, with a small full-ink
    // crescent and open ocellus between them. Lines follow the wing cells.
    let marks=fill('url(#fine-screen)',p('M26 -11 C49 -47 67 -92 99 -111 Q116 -121 139 -131 Q108 -106 92 -75 Q67 -31 41 -16Z'));
    marks+=reserve(p('M35 -17 C54 -41 63 -74 82 -94 Q65 -60 59 -44 Q49 -26 35 -17Z M61 -23 Q82 -47 95 -76 Q111 -102 130 -114 C117 -99 110 -79 100 -59 Q91 -42 76 -31Z M71 -19 Q100 -44 111 -66 Q123 -90 138 -100 Q125 -81 119 -66 Q107 -42 88 -28Z'));
    // A narrow, interrupted transverse band divides the median field from
    // its spotted outer margin.
    marks+=reserve(p('M72 -92 Q87 -96 100 -91 Q110 -86 117 -90 Q123 -98 139 -97 L139 -92 Q128 -94 121 -85 Q115 -78 105 -83 Q90 -94 72 -86Z'));
    marks+=reserve(e(83,-73,13,6.6,-49))+e(83.4,-73.3,8.7,4.35,-49)+reserve(e(85.3,-76.4,2.7,1.35,-43));
    marks+=reserve(p('M102 -108 Q116 -119 128 -124 Q119 -115 102 -108Z M45 -24 Q71 -52 79 -68 Q74 -47 45 -24Z'));
    marks+=l('M45 -26 Q57 -55 69 -71 M47 -20 Q75 -45 82 -57 M71 -95 Q92 -112 113 -119',.67,'white');
    for(const [x,y,a] of [[137,-108,-71],[130,-92,-63],[124,-78,-53],[117,-64,-55],[107,-50,-50],[95,-37,-37],[84,-29,-31]]){
      marks+=reserve(e(x,y,3.5,1.45,a));
    }
    wings+=clipped('forewing-contour',fore,marks);
  }
  let body=p('M-8 -5 C-6 -10 0 -12 6 -11 Q11 -20 21 -19 L21 -21 Q31 -23 39 -16 L43 -18 Q48 -15 52 -9 L57 -8 L56 -4 Q72 2 87 12 Q95 17 100 26 Q83 24 67 19 Q49 16 40 11 Q26 14 17 10 L15 12 L10 6 Q4 9 -2 8 Q-10 7 -8 -5Z');
  const antenna=l('M-3 -7 Q-21 -33 -46 -36 M1 -9 Q-10 -35 -33 -45',1.65);
  let feather='';
  if(detail){
    // The short paired combs emerge from continuous antenna shafts.
    for(let i=1;i<=12;i++){
      const t=i/14, u=1-t;
      const x=-3*u*u-42*t*u-46*t*t;
      const y=-7*u*u-66*t*u-36*t*t;
      const h=2.6*Math.sin(Math.PI*t)+.7;
      feather+=l(`M${x} ${y} q-1 -2 -0.6 ${-h-2} M${x} ${y} q-2 0 -3 ${h*.65}`,.88);
    }
    for(let i=1;i<11;i++){
      const t=i/12,x=1-32*t,y=-9-50*t+14*t*t;
      feather+=l(`M${x} ${y} l-1 ${-2.6*Math.sin(Math.PI*t)-1.5}`,.83);
    }
    const leg=l('M22 6 Q18 13 13 16 L9 25 Q5 28 0 26 M35 8 L32 13 L27 20 L22 19',1.25);
    body+=leg;
    body+=reserve(p('M4 -8 Q8 -12 14 -11 Q9 -8 8 -3Z M11 -10 Q18 -16 26 -15 Q19 -12 15 -7Z M16 -8 Q25 -14 32 -12 Q26 -11 20 -6Z M24 -6 Q34 -13 41 -11 Q36 -9 28 -4Z M38 -3 Q43 -7 52 -5 Q44 -3 41 1Z M45 7 Q51 3 58 1 L63 3 Q53 4 50 10Z M57 12 Q62 7 69 7 L72 9 Q65 9 61 14Z M70 17 Q75 12 79 13 L82 15 Q77 15 74 19Z M82 20 Q84 17 87 17 L90 19 L85 21Z'));
    body+=l('M27 3 l3 -2 M29 6 l4 -2 M35 2 l4 -2 M18 1 l3 -2',.85,'white');
  }
  return wings+body+antenna+feather+reserve(e(-3,-4,3.05,2.63,-17))+e(-2.8,-3.9,1.68,1.7);
}
function luna(detail){
  const half=p('M-3 -9 C-24 -22 -64 -45 -80 -72 Q-87 -44 -77 -25 Q-65 -1 -31 9 Q-64 15 -51 39 C-40 51 -41 70 -58 84 Q-37 83 -22 58 Q-4 41 -3 20Z')+reserve(p('M-10 -8 Q-35 -33 -70 -54 Q-39 -36 -10 -8Z')+e(-45,-23,9,4,32)+e(-33,29,7,3,-35));
  const margin=detail?reserve(p('M-12 0 Q-42 -10 -68 -40 Q-52 -15 -17 7Z M-11 18 Q-30 31 -37 52 Q-24 35 -11 28Z')+e(-61,-31,4.3,2.3,23)+e(-54,-11,3.2,1.6,10)):'';
  return half+margin+transform('scale(-1 1)',half+margin)+p('M-5 -18 Q-13 -12 -6 6 Q-5 34 0 44 Q8 27 7 5 Q14 -11 5 -18 Q0 -26 -5 -18Z')+l('M-3 -20 Q-10 -38 -22 -40 M2 -20 Q8 -38 21 -41',2);
}
const dotted = (d,w=2) => l(d,w,'black','stroke-dasharray="2.1 6.6"');
export function visitors(params,detail){
  const hero=params.feedingMoth,flower=params.heroFlower, mouth=anchor(hero,-5,2.8),target=anchor(flower,2,-100);
  const nectar=l(`M${coord(mouth)} C${mouth[0]-27} ${mouth[1]+6} ${mouth[0]-16} ${mouth[1]+31} ${mouth[0]-37} ${mouth[1]+44} Q${target[0]-1} ${target[1]-17} ${coord(target)}`,3.8);
  const tracks=dotted('M1295 169 C1239 113 1188 172 1209 206 C1234 242 1260 209 1240 195 C1213 176 1171 241 1165 263 Q1154 300 1094 313')+dotted('M392 519 C419 504 465 518 475 542 C482 565 451 556 463 538 C479 516 507 510 537 503',1.85);
  return group('flight-trails',tracks)+group('hawk-moth',place(hero,hawkmoth(detail))+nectar)+group('luna-moth',place(params.smallMoth,luna(detail)));
}
