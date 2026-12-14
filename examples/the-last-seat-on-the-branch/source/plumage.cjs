const {path:P,group,transform,lens}=require('./drawing.cjs');
const {flecks}=require('./print.cjs');

function chestMarks(k,seed){
 // Open, cupped breast feathers, wider and farther apart down the turning belly.
 let s='';
 const bars=[[-14,-143,.78,5],[8,-145,.74,2],[28,-146,.66,-13],
  [-28,-124,.92,13],[-4,-125,.99,10],[22,-125,.88,5],[44,-126,.73,-11],
  [-43,-105,.87,23],[-17,-102,1.07,18],[12,-102,.95,8],[39,-105,.82,-7],[61,-110,.76,-22],
  [-57,-84,.76,27],[-31,-81,1.02,20],[-4,-79,.99,14],[23,-82,.82,0],[48,-88,.74,-13],
  [-45,-63,.70,17],[-18,-60,.76,15],[10,-63,.66,6],[35,-70,.54,-10]];
 for(const [x,y,z,a] of bars){
  s+=transform(P('M-7.7 -3.6 Q-2.9 -4.1 .8 1.5 Q3.5 -1.3 8.3 -2.4 Q6.2 2.4 1.1 5.3 Q-4 3.1 -7.7 -3.6Z',y< -110?k.mantle:k.body),'translate('+x+' '+y+') rotate('+a+') scale('+z+')');
 }
 // A band of warm down tucked inside the outer silhouette.
 for(const [x,y,a,l,w] of [[66,-106,-72,11,2.4],[79,-96,-68,9,2.0],[71,-81,-57,11,2.4],[58,-75,-47,9,2],[-78,-52,32,15,3],[-64,-41,29,14,2.8],[-45,-33,24,11,2],[-25,-26,12,9,1.8]]){
  s+=lens(x,y,a,l,w,'#F2A971');
 }
 s+=flecks(seed+1,1450,r=>{let x=-145+250*r(),y=-185+176*r();const right=88-(y+70)**2/145;const edge=Math.min(Math.abs(x-right),Math.abs(y+22));return r()>Math.exp(-edge/15)*.8?null:[x,y,.18+.85*r()**2]},k.mantle,.48);
 return group(s,'clip-path="url(#bellyCut)"');
}
function wingMarks(k,seed){
 let s=P('M-45 -156 Q-41 -100 -79 -67 Q-109 -42 -139 -39 Q-94 -65 -76 -104 Q-54 -128 -45 -156Z',k.wingShade);
 // Primary vanes follow the visible sweep to the wing tips.
 const slits=[
 'M-53 -145 C-54 -117 -77 -79 -113 -56 Q-81 -83 -65 -116 Q-59 -129 -53 -145Z',
 'M-66 -153 Q-78 -100 -132 -56 Q-96 -91 -85 -115Z',
 'M-80 -152 Q-96 -110 -148 -62 Q-114 -99 -98 -130Z',
 'M-101 -133 Q-118 -99 -152 -72 Q-128 -99 -116 -122Z'];
 slits.forEach((d,i)=>s+=P(d,i===0?'#D97C51':'#C56B49'));
 s+=P('M-93 -174 Q-124 -166 -136 -129 Q-126 -138 -124 -139 Q-130 -125 -136 -114 Q-125 -121 -114 -132 Q-114 -124 -118 -116 Q-104 -124 -95 -137 Q-96 -128 -98 -122 Q-82 -130 -72 -146 Q-72 -142 -73 -138 Q-56 -147 -52 -165 Q-67 -181 -93 -174Z',k.mantle);
 for(const [x,y,a,l,w] of [[-119,-144,-45,12,3.5],[-105,-151,-34,11,3],[-91,-156,-26,10,2.7],[-111,-136,-45,10,2.4],[-96,-143,-33,10,2.6],[-81,-149,-31,9,2.2]]){
  s+=lens(x,y,a,l,w,'#DB8255');
 }
 s+=flecks(seed+2,580,r=>{let t=r(),y=-162+t*83,x=-136+(1-t)*21+27*r()**2;return [x,y,.23+.68*r()**2]},'#E18C62',.51);
 return group(s,'clip-path="url(#wingCut)"');
}
function headMarks(k,seed){
 let s='';
 // Alternating cut and uncut bars arc radially around the facial ruff.
 const lines=[[-111,-216,-16,9,2.5],[-109,-203,-28,10.5,2.8],[-103,-191,-34,11,2.7],[-95,-181,-45,10,2.9],[-83,-172,-55,9,2.7],[-69,-166,-62,8,2.5],[-55,-162,-72,7.5,2.2],[-40,-159,-83,6.5,2],[-23,-158,-87,7,2.1],[0,-161,-98,7,2.1],[17,-166,-111,6.5,2],[33,-174,-122,7,1.9],[48,-183,-133,7,1.8],[61,-196,-147,7,2]];
 for(const [x,y,a,l,w] of lines)s+=lens(x,y,a,l,w,'#CC875A');
 return group(s,'clip-path="url(#ruffCut)"');
}
function crownMarks(k,seed){
 let s=P('M-118 -258 L-101 -246 Q-111 -245 -119 -238Z',k.wingShade)+P('M64 -260 L65 -242 Q61 -245 54 -244Z',k.wingShade);
 for(const [x,y,a,l,w] of [[-63,-250,61,7,2.5],[-51,-250,64,10,3],[-38,-248,66,12,3],[-25,-246,71,11,3],[-14,-243,74,8,2],[-35,-238,49,7,2.3],[-19,-235,68,7,2]]){
  s+=lens(x,y,a,l,w,'#DD8657');
 }
 return s;
}
function cheeks(k,seed){
 let s='';
 for(const [x,y,a,l,w] of [[-88,-213,20,8,1.8],[-85,-207,14,11,2],[-81,-201,13,9,1.5],[-72,-198,8,5,1.4],[15,-196,-11,8,1.4],[21,-193,-13,9,1.7],[34,-192,-13,6,1.3]]){
  s+=lens(x,y,a,l,w,'#E8BA81');
 }
 s+=flecks(seed+3,1200,r=>{const x=-105+173*r(),y=-240+70*r();return r()<Math.exp(-Math.min(Math.abs(x+86),Math.abs(y+176))/7)*.5?[x,y,.19+.75*r()**2]:null},'#CA976D',.56);
 return group(s,'clip-path="url(#discCut)"');
}
function visitorMarks(k){
 let s=P('M7 -1 Q25 -7 46 -30 Q32 -9 17 1 Q33 -4 47 -16 Q34 0 15 5 Q10 5 7 -1Z',k.birdLight);
 s+=P('M14 6 Q31 4 47 -6 Q33 7 21 8Z',k.bird);
 for(const [x,y,a,l,w] of [[4,-3,-41,6,1.5],[10,-8,-49,5.4,1.4],[-16,10,30,4,1.1],[-11,14,31,3,1]])s+=lens(x,y,a,l,w,k.disc);
 s+=P('M-20 -.9 Q-17 -7 -10 -8 Q-16 -4 -17 -.6Z',k.birdLight);
 return s;
}
module.exports={chestMarks,wingMarks,headMarks,crownMarks,cheeks,visitorMarks};
