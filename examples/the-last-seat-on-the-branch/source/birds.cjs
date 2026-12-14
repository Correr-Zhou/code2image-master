const {chestMarks,wingMarks,headMarks,crownMarks,cheeks,visitorMarks}=require('./plumage.cjs');
const {path:P,circle:C,line:L,group}=require('./drawing.cjs');
const {barkAt,plane}=require('./scene.cjs');
const body='M-132 -193 C-127 -235 -96 -247 -64 -237 Q-10 -232 36 -191 C70 -161 88 -130 97 -103 Q113 -64 97 -54 Q87 -47 70 -54 Q59 -35 39 -38 Q29 -21 7 -23 Q-7 -10 -29 -12 Q-51 -1 -78 -17 C-118 -32 -153 -75 -157 -116 Q-163 -164 -132 -193Z';
const bib='M-62 -175 Q-18 -185 18 -170 Q58 -171 74 -139 Q96 -104 108 -61 L110 2 L-153 2 Q-128 -29 -113 -52 Q-68 -93 -62 -175Z';
const wing='M-90 -177 C-123 -175 -134 -151 -140 -116 Q-150 -71 -171 -42 Q-155 -43 -140 -49 Q-144 -41 -150 -37 Q-128 -38 -112 -52 Q-117 -45 -122 -41 Q-89 -49 -61 -81 Q-30 -115 -36 -147 Q-39 -177 -67 -180 Q-77 -181 -90 -177Z';
const head='M-125 -269 Q-108 -260 -86 -247 Q-51 -261 -15 -255 Q21 -253 45 -248 Q58 -256 73 -271 Q83 -230 66 -197 Q49 -162 7 -150 Q-45 -136 -88 -158 Q-130 -179 -129 -229 Q-128 -255 -125 -269Z';
const ruff='M-115 -227 Q-105 -250 -70 -245 Q-32 -243 -10 -211 Q4 -235 36 -243 Q64 -248 73 -227 Q75 -196 47 -175 Q20 -157 -13 -152 Q-68 -151 -99 -179 Q-118 -196 -115 -227Z';
const disks='M-104 -220 Q-89 -242 -59 -239 Q-25 -239 -6 -204 Q0 -224 23 -235 Q51 -247 67 -227 Q71 -201 53 -190 Q35 -178 13 -179 Q0 -179 -8 -187 Q-23 -170 -47 -170 Q-80 -169 -99 -195 Q-110 -210 -104 -220Z';

function feet(project,g,k){
 const perch=barkAt(g.owl+g.plantedOffset,.55,g),base=barkAt(g.owl,0,g);
 let s=P('M4 -29 Q9 -30 13 -24 Q6 -15 4 -6 L-7 -4 Q-3 -16 4 -29Z',k.foot);
 s+=P('M-19 0 Q-18 -11 -9 -14 Q1 -16 10 -10 Q18 -5 17 8 Q13 0 8 -2 Q12 4 8 13 Q6 5 1 0 Q4 6 0 15 Q-2 8 -7 2 Q-13 -3 -19 0Z',k.honey);
 let grip=plane(project,perch,s,undefined,undefined,'weight-bearing-foot');
 let bent=P('M72 -65 Q89 -57 88 -46 Q90 -37 83 -32 Q76 -26 65 -26 L59 -33 Q73 -37 76 -43 Q78 -48 67 -52Z',k.foot);
 bent+=P('M70 -34 Q68 -28 61 -26 Q56 -26 52 -28 Q48 -27 46 -21 Q44 -25 46 -30 Q43 -29 41 -25 Q39 -32 47 -36 Q41 -35 38 -31 Q37 -38 45 -41 Q51 -44 58 -38Z',k.honey);
 return grip+plane(project,[g.owl,base[1],base[2]+9],bent,undefined,undefined,'trailing-foot');
}
function owl(project,g,k,defs,detail,seed){
 const base=barkAt(g.owl,0,g);
 const layer=(x,y,z,s,u,v,id)=>plane(project,base.map((n,i)=>n+[x,y,z][i]),s,u,v,id);
 let tail=P('M-81 -86 Q-40 -61 2 -63 Q-26 -19 -87 23 Q-94 29 -94 16 L-92 5 L-109 13 Q-116 17 -112 3Z',k.wingShade);
 if(detail){tail+=P('M-92 -3 Q-62 -36 -41 -48 Q-61 -22 -92 -3Z','#CE7852')+P('M-81 8 Q-53 -21 -32 -37 Q-49 -15 -81 8Z',k.mantle)}
 let s=layer(-10,-15,-7,tail,undefined,undefined,'tail');
 s+=feet(project,g,k);
 defs.push('<clipPath id="bellyCut">'+P(body,'white')+'</clipPath>');
 let chest=P(body,k.body)+group(P(bib,k.breast),'clip-path="url(#bellyCut)"');
 if(detail)chest+=chestMarks(k,seed);
 s+=layer(0,0,0,chest,[1,0,-.13],[.17,.93,.04],'owl-breast');
 let folded=P(wing,k.wing)+P('M-89 -170 Q-123 -153 -132 -116 Q-136 -93 -149 -67 Q-117 -77 -93 -101 Q-64 -129 -67 -153 Q-69 -171 -89 -170Z',k.mantle);
 defs.push('<clipPath id="wingCut">'+P(wing,'white')+'</clipPath>');
 if(detail)folded+=wingMarks(k,seed);
 s+=layer(-10,-3,11,folded,[.99,0,.18],[.11,.94,0],'folded-wing');
 defs.push('<clipPath id="ruffCut">'+P(ruff,'white')+'</clipPath>','<clipPath id="discCut">'+P(disks,'white')+'</clipPath>');
 let mask=P(head,k.mantle);
 if(detail)mask+=crownMarks(k,seed);
 mask+=P(ruff,k.face);
 if(detail)mask+=headMarks(k,seed);
 mask+=P(disks,k.disc);
 if(detail)mask+=cheeks(k,seed);
 for(const [x,y,r] of [[-32,-204,16],[47,-212,13.8]]){
  mask+=C(x,y,r,k.iris)+C(x+2.4,y+.65,r-2.35,k.eye)+C(x+5.1,y-4.2,2.7,k.ivory);
 }
 mask+=P('M-15 -194 Q-6 -199 5 -194 Q6 -180 -2 -172 Q-4 -180 -10 -184Z',k.honey)+P('M0 -192 Q4 -195 5 -194 Q6 -180 -2 -172 Q0 -180 0 -192Z',k.foot);
 s+=layer(-50,13,16,mask,[.97,.075,-.26],[-.06,.92,0],'turned-head');
 return group(s,'id="owl"');
}

function visitor(project,params,k,defs,detail,seed){
 const {center,scale}=params,placer=(s,z,u,v,id)=>plane(project,[center[0],center[1],center[2]+z],s,u.map(c=>c*scale),v.map(c=>c*scale),id);
 let bird=P('M4 -2 Q15 -16 19 -41 Q21 -53 24 -58 Q27 -61 29 -52 Q33 -36 27 -18 Q33 -24 35 -35 Q40 -23 31 -8 Q26 1 15 7Z',k.birdDeep);
 bird+=P('M7 8 Q25 7 57 -5 L49 4 L59 1 Q55 9 37 17 L17 20Z',k.birdDeep);
 bird+=L('M0 24 Q-1 30 -8 34 L-15 34 M-8 34 L-6 37 M13 23 Q13 29 9 32 L3 33 M9 32 L9 35',k.foot,1.8);
 bird+=P('M-24 5 Q-22 -8 -12 -12 Q-2 -17 8 -10 Q17 -3 22 0 L38 7 Q29 21 13 25 Q-2 29 -15 19 Q-21 14 -24 5Z',k.bird);
 bird+=P('M-22 5 Q-12 9 1 2 Q1 17 23 20 Q8 30 -5 25 Q-20 21 -22 5Z',k.birdLight);
 bird+=P('M-22 5 Q-15 8 -6 5 Q-7 12 -1 18 Q-14 21 -20 14Z',k.bib);
 bird+=P('M0 0 Q21 -9 50 -43 Q55 -49 57 -46 Q58 -36 48 -21 Q54 -25 59 -33 Q60 -24 48 -10 L57 -16 Q57 -8 44 1 L50 0 Q41 9 23 11 Q9 12 0 0Z',k.birdWing);
 bird+=P('M-39 3 L-22 -.5 L-22 6Z',k.honey)+P('M-39 3 L-22 3 L-22 6Z',k.foot)+C(-12,-3.2,3,k.eye)+C(-11.3,-4.3,.65,k.ivory);
 if(detail)bird+=visitorMarks(k);
 return placer(bird,0,[.96,-.15,.23],[0,1,0],'arriving-bird');
}
module.exports={owl,visitor};
