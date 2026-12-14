import {path as p,group,place,stroke as l,ellipse as e,reserve,transform,fill,coord,anchor} from './shapes.mjs';

// Two sides of the main stalk enclose a broad, tapering sweep. Its branch
// shoulders are embedded in the parent contour, even where the leaf turns.
const stems = [
  'M170 736 C296 692 431 680 541 628 C631 584 705 538 751 481 L756 484 C710 546 643 591 547 638 C432 695 290 712 210 736Z',
  'M329 696 C374 677 414 639 414 580 L418 580 C422 629 398 665 363 688Z',
  'M393 654 C370 650 348 637 333 610 L335 608 Q361 643 397 648Z',
  'M602 605 C710 611 781 655 919 621 C1008 600 1080 565 1125 519 L1130 523 C1092 568 1010 611 922 628 C779 661 693 624 599 613Z',
  'M1009 594 Q1053 590 1094 607 L1094 610 Q1043 596 1002 600Z',
];
function leaf(x,y,a,sx,sy,detail) {
  const d='M0 2 C-9 -11 -25 -19 -35 -30 Q-45 -42 -41 -56 Q-36 -67 -44 -81 C-50 -95 -68 -101 -75 -116 C-55 -110 -39 -111 -23 -99 Q-3 -85 -4 -72 C11 -57 15 -43 12 -31 Q11 -17 0 2Z';
  let marks=p(d)+reserve(p('M-1 -4 C2 -30 -8 -49 -21 -71 Q-37 -96 -59 -104 C-37 -98 -21 -83 -13 -67 Q6 -35 -1 -4Z'));
  if(detail) {
    // The lower lobe has a broad screened surface. Branching veins stay solid.
    marks+=fill('url(#fine-screen)',p('M-2 -8 Q3 -33 -13 -68 Q-4 -50 -2 -40 Q4 -27 -2 -8Z M-18 -83 Q-38 -99 -60 -107 Q-46 -107 -26 -97Z'));
    marks+=reserve(p('M-6 -33 Q-23 -38 -34 -51 Q-22 -43 -8 -40Z M-12 -55 Q-25 -63 -34 -77 Q-22 -65 -13 -63Z M-22 -76 Q-36 -84 -43 -95 Q-33 -85 -24 -83Z M0 -23 Q4 -27 8 -41 Q8 -30 1 -20Z M-4 -50 Q-2 -61 -5 -70 Q1 -62 -3 -47Z'));
    marks+=l('M-22 -90 Q-36 -99 -47 -102 M-28 -35 Q-35 -40 -38 -44',.9,'white');
  }
  return transform(`translate(${x} ${y}) rotate(${a}) scale(${sx} ${sy})`,marks);
}
function bud(x,y,a,s) {
  return place([x,y,a,s],p('M0 3 C-4 -8 -15 -15 -18 -31 C-29 -55 -8 -63 -5 -87 Q-1 -82 0 -74 Q9 -86 10 -98 C20 -79 16 -61 21 -50 Q32 -25 8 -6Z')+reserve(p('M2 -6 Q-6 -39 1 -58 Q8 -74 9 -81 Q10 -65 6 -53 Q0 -31 2 -6Z M-3 -16 Q-18 -30 -16 -44 Q-13 -30 -3 -16Z')));
}
function crown(detail) {
  let shape=p('M-3 4 C-16 -26 -33 -52 -60 -66 C-84 -81 -96 -96 -111 -111 Q-83 -111 -67 -105 C-79 -118 -84 -134 -91 -148 C-69 -142 -51 -135 -39 -124 Q-50 -148 -48 -172 C-35 -161 -14 -155 -8 -141 C-7 -165 5 -180 7 -193 C23 -181 30 -163 29 -146 Q44 -161 58 -181 C64 -164 59 -145 54 -131 Q77 -143 95 -158 Q96 -137 76 -113 Q97 -121 121 -125 C105 -105 97 -92 76 -82 Q100 -84 111 -84 Q87 -65 61 -60 C27 -48 18 -21 5 3Z');
  shape+=reserve(p('M-4 -10 Q-25 -65 -85 -99 Q-31 -77 -4 -10Z M-7 -24 C-29 -79 -50 -110 -77 -134 C-48 -116 -21 -81 -7 -24Z M-4 -40 C-18 -95 -27 -125 -42 -156 Q-18 -126 -4 -40Z M4 -26 C4 -82 9 -128 9 -176 Q20 -126 4 -26Z M7 -19 C21 -71 43 -108 83 -141 Q45 -100 7 -19Z M16 -27 Q42 -73 95 -108 Q48 -74 16 -27Z M17 -20 Q48 -60 84 -67 Q46 -56 17 -20Z'));
  if(detail){
    // Outer tepals curl narrow; the front lips broaden and leave a pale throat.
    shape=p('M-3 5 C-11 -9 -19 -31 -37 -42 C-59 -57 -88 -66 -110 -104 Q-120 -119 -126 -119 C-118 -133 -96 -108 -74 -109 C-92 -121 -82 -150 -105 -163 Q-88 -166 -78 -156 Q-63 -140 -42 -134 Q-56 -147 -49 -171 Q-46 -185 -52 -193 C-29 -188 -26 -165 -12 -160 Q-1 -156 1 -144 C-1 -165 15 -180 13 -200 Q13 -209 7 -214 C29 -211 39 -193 37 -178 Q34 -157 37 -145 C42 -164 64 -176 65 -196 Q77 -180 68 -158 Q59 -138 62 -131 C77 -144 95 -147 111 -167 C115 -147 104 -128 88 -117 Q77 -110 74 -102 Q96 -115 113 -112 Q125 -112 133 -120 C133 -107 114 -89 94 -83 Q78 -76 69 -64 Q94 -71 103 -65 Q110 -62 122 -67 C114 -49 90 -50 67 -48 C40 -47 16 -19 6 4Z');
    // Ink seats beneath the fold where lobes curl back. Paper channels open
    // progressively into the large central passage and close at the calyx.
    shape+=fill('url(#fine-screen)',p('M-3 -6 Q-29 -69 -94 -99 Q-71 -72 -47 -57 Q-20 -37 -3 -6Z M-7 -25 Q-21 -87 -72 -133 Q-59 -100 -40 -79 Q-20 -54 -7 -25Z M14 -27 C36 -81 75 -96 101 -142 Q84 -113 59 -102 Q26 -81 14 -27Z M12 -20 Q46 -59 95 -61 Q74 -49 55 -50 Q32 -42 12 -20Z'));
    shape+=reserve(p('M-3 -13 Q-26 -63 -91 -102 Q-60 -91 -37 -66 Q-11 -39 -3 -13Z M-4 -29 C-19 -67 -41 -109 -77 -144 Q-41 -130 -14 -74 Q-7 -54 -4 -29Z M-1 -31 Q-13 -96 -34 -145 Q-11 -124 -5 -84Z M5 -24 Q12 -74 38 -105 Q23 -75 13 -43Z M13 -23 Q40 -77 99 -104 Q61 -82 41 -59Z M20 -18 Q49 -53 91 -58 Q49 -45 20 -18Z'));
    // A folded lobe turns outward, showing its lighter screen. The open paper
    // below it exposes the bases of the vermilion stamens and blue tongue.
    shape+=reserve(p('M-35 -138 C-23 -126 -14 -133 -3 -145 Q13 -164 25 -164 Q15 -151 24 -144 Q37 -131 55 -149 C48 -125 32 -110 14 -102 Q-2 -96 -9 -72 C-9 -101 -21 -119 -35 -138Z'));
    shape+=fill('url(#open-screen)',p('M-34 -139 C-18 -129 -10 -137 -2 -147 Q10 -163 25 -164 Q8 -156 3 -135 C-1 -121 -10 -120 -16 -119Z M17 -106 Q37 -129 54 -148 Q47 -126 34 -116Z'));
    shape+=reserve(p('M-103 -160 Q-88 -157 -79 -144 Q-66 -129 -49 -122 Q-74 -127 -86 -145Z M-46 -188 Q-35 -183 -33 -173 Q-26 -154 -15 -151 Q-34 -151 -36 -168Z M112 -165 Q107 -141 88 -129 Q100 -140 103 -150Z M15 -204 Q31 -190 23 -171 Q26 -188 15 -196Z'));
    // Incised ribs, drawn as converging tapered lines rather than global grain.
    shape+=l('M-12 -43 Q-35 -91 -59 -111 M-17 -68 Q-33 -106 -48 -120 M-9 -73 Q-17 -108 -23 -119 M24 -52 Q49 -84 74 -95 M36 -58 Q59 -82 80 -88 M-38 -65 Q-60 -89 -76 -94',.85,'white');
    shape+=p('M-2 2 Q-9 -17 -18 -33 Q-21 -39 -25 -44 Q-13 -40 -7 -29 Q-6 -57 -14 -68 Q-1 -61 4 -36 Q11 -53 22 -65 Q21 -48 13 -31 Q30 -40 39 -43 Q23 -30 17 -15 L6 6Z');
    shape+=reserve(p('M1 -3 Q2 -26 -5 -43 Q4 -36 4 -13Z M8 -7 Q12 -23 24 -32 Q15 -20 8 -7Z'));
  }
  return shape;
}
function sideFlower(detail) {
  let side=p('M-3 2 Q-13 -31 -44 -46 C-65 -55 -77 -74 -90 -87 Q-74 -85 -55 -84 Q-70 -99 -76 -119 Q-53 -116 -37 -106 Q-44 -120 -39 -140 Q-15 -133 -7 -119 Q-7 -142 9 -155 Q23 -142 21 -122 Q38 -144 59 -151 Q63 -132 53 -118 Q78 -129 93 -125 Q85 -104 66 -93 Q87 -99 100 -96 Q86 -70 63 -65 Q71 -62 82 -62 Q68 -49 44 -46 C21 -35 10 -6 4 2Z')+reserve(p('M-4 -15 Q-21 -62 -67 -85 Q-25 -69 -4 -15Z M-3 -28 Q-18 -83 -54 -108 Q-17 -87 -3 -28Z M3 -27 Q1 -91 9 -136 Q16 -104 3 -27Z M10 -21 Q28 -77 71 -110 Q33 -75 10 -21Z M11 -16 Q34 -56 73 -76 Q36 -52 11 -16Z'));
  if(detail){
    side+=fill('url(#open-screen)',p('M-1 -10 Q-18 -54 -66 -80 Q-49 -56 -29 -48 Q-13 -37 -1 -10Z M5 -22 Q15 -83 48 -126 Q41 -104 23 -76Z M14 -20 Q38 -55 70 -64 Q40 -44 14 -20Z'));
    side+=reserve(p('M-26 -105 Q-10 -110 2 -125 Q-3 -111 9 -104 Q21 -98 38 -112 Q36 -98 15 -85 Q1 -77 0 -63 Q-5 -90 -26 -105Z')+
      p('M-68 -115 Q-57 -112 -49 -104 Q-61 -106 -68 -115Z M10 -147 Q16 -135 15 -129 Q11 -134 10 -147Z M72 -116 Q63 -103 53 -99 Q64 -109 72 -116Z'));
    side+=l('M-14 -28 Q-35 -61 -54 -66 M20 -43 Q42 -76 55 -82',1,'white');
    for(const [x,y] of [[-6,-139],[12,-145],[25,-136],[35,-131]]){
      side+=l(`M1 -81 Q${x-6} -113 ${x} ${y}`,1.7)+e(x,y,4,2.1,-47);
    }
  }
  return side;
}
export function botany(params,detail){
  const flower=params.heroFlower, visitor=params.feedingMoth;
  const stamens=[[-16,-91,-6,1],[0,-92,1,1],[10,-95,8,4],[17,-84,17,9],[26,-92,19,1]];
  let filaments='';
  for(const [baseX,baseY,tipX,tipY] of stamens){
    const start=anchor(flower,baseX,baseY), end=anchor(visitor,tipX,tipY);
    filaments+=l(`M${coord(start)} Q${end[0]-28} ${end[1]+14} ${coord(end)}`,2.3)+e(end[0],end[1],7.0,3.3,-29);
  }
  if(detail){
    const start=anchor(flower,3,-96);
    for(const [px,py] of [[-19,0],[-13,-8],[1,-15],[12,-8],[25,5],[-8,-16]]){
      const end=anchor(visitor,px,py);
      filaments+=l(`M${coord(start)} Q${end[0]-24} ${end[1]+15} ${coord(end)}`,1.75)+e(end[0],end[1],4.8,2.1,-23);
    }
  }
  let pollen=place(visitor,e(9,-4,3.1,1.9,26)+e(18,-5,2.4,1.6,-11)+e(27,-3,1.7,1.4)+e(5,-10,2.6,1.8,-42));
  const plants=stems.map(p).join('')+
    leaf(300,702,-49,1.09,.96,detail)+leaf(494,652,-50,1.27,1.13,detail)+leaf(617,596,109,1.12,1.2,detail)+
    leaf(845,636,108,1.03,1.15,detail)+leaf(969,610,-9,.88,.86,detail)+
    bud(416,580,-27,.73)+bud(335,610,-44,.37)+bud(1093,608,113,.51)+
    place(flower,crown(detail))+place([1127,522,38,.8],sideFlower(detail));
  return group('flowering-branches',plants)+group('pollen-and-stamens',filaments+pollen);
}
