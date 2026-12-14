'use strict';

/* The built west edge and the sedimentary east edge meet at the two locks.
   The same coast paths close the water fill and trim every water contour. */
const west = 'M615 151 H649 V179 H620 V193 H671 V207 H642 V220 H620 V236 H656 V249 H675 V261 H640 V278 H677 V292 H651 V313 H687 V329 H668 V343 H684 V355 H699 V375 H710 V390 H717 V444 H701 V461 H684 V480 H670 V502 H658 V520 H675 V533 H652 V555 H642 V580 H660 V597 H632 V617 H648 V635 H622 V650 H639 V665 H611 V687 H626 V704 H600 V721 H615 V741 H593 V762';
const east = 'M1016 151 C1002 177 975 199 974 225 C974 239 982 248 969 269 C961 280 946 288 939 300 C929 316 931 329 923 343 C911 361 894 367 889 383 C884 399 874 406 876 425 C876 441 888 456 893 467 C902 488 922 499 932 516 C948 539 947 552 960 570 C974 590 999 605 1014 622 C1032 643 1029 655 1041 674 C1054 696 1072 718 1081 762';
const waterShape = west+' L1081 762 '+reverseCubic(east)+' Z';

// Reversal keeps the shore editable as a single top-to-bottom sequence.
function reverseCubic(path){
  const numbers=path.match(/-?\d+(?:\.\d+)?/g).map(Number);
  let at=numbers.splice(0,2);
  const reversed=[];
  while(numbers.length){
    const [a,b,c,d,x,y]=numbers.splice(0,6);
    reversed.unshift('C'+[c,d,a,b,...at].join(' '));
    at=[x,y];
  }
  return reversed.join(' ');
}
module.exports=function geography({tag,group,rect,inkPath,rule,C}){
  const waterClip=tag('clipPath',{id:'water-clip'},inkPath(waterShape,'white'));
  const eastLand=tag('clipPath',{id:'tern-land-clip'},inkPath(east+' H1600 V151 Z','white'));
  const bounds=tag('clipPath',{id:'map-clip'},rect(0,151,1600,611,'white'));
  const defs=tag('defs',{},waterClip+eastLand+bounds);
  const paths=(ds,fill,stroke,weight)=>ds.map(d=>inkPath(d,fill,stroke,weight)).join('');
  const eastContours=[];
  for (const dx of [12,25,42,64,92,126]) {
    eastContours.push(inkPath(east,'none','#CED0BE',dx<=25?1:.75,{transform:'translate('+dx+' -1)'}));
  }
  // Curves stop outside the headland groups and leave the track approaches quiet.
  const reliefMask=tag('clipPath',{id:'headlands'},inkPath('M899 151 H1179 L1103 219 Q1070 239 1076 269 Q1061 317 945 348 H889 Z M904 531 Q956 535 997 582 Q1064 618 1112 626 Q1183 651 1196 762 H914 Z','white'));
  const tideLines=[];
  for(const dx of [7,16,28,44,66]){
    tideLines.push(inkPath(east,'none','#A8C9C7',dx<20?1:.8,{transform:'translate(-'+dx+' 0)'}));
  }
  // Lesser basin edges and berths belong to the western quay system.
  const piers=paths([
    'M537 170 H590 V185 H604','M539 184 H577 V198 H602',
    'M570 211 V226 H604','M548 214 H558 V235 H606',
    'M583 244 H608 V265 H628','M572 270 H608 V288 H636',
    'M589 296 H624 V312 H647','M594 325 H628 V341 H653',
    'M578 588 H620 V605 H598 V622 H567',
    'M547 637 H602 V646 H578','M521 655 H568 V666 H596',
    'M552 680 H583 V694 H561','M525 708 H584 V720 H567',
    'M511 744 H551 V734 H583'
  ],'none','#D6D4C3',1.4);
  const sheds=[];
  for (const [x,y,w,h] of [
    [549,168,27,5],[554,177,16,4],[568,205,29,5],[577,217,21,4],
    [591,249,13,6],[585,274,17,5],[604,299,12,5],[609,327,14,5],
    [577,591,34,5],[574,601,19,4],[553,638,22,4],[536,657,22,5],
    [557,682,17,4],[538,709,26,4],[519,747,27,4]
  ]) sheds.push(rect(x,y,w,h,'#DCD9C8'));
  const tidal=tag('g',{'clip-path':'url(#water-clip)'},tideLines.join(''));
  const relief=tag('g',{'clip-path':'url(#headlands)'},tag('g',{'clip-path':'url(#tern-land-clip)'},eastContours.join('')));
  const shores=inkPath(waterShape,C.water)+tidal+relief+
    inkPath(west,'none','#9CB7B2',1.2)+inkPath(east,'none','#9FBAB2',1.1)+
    group('foundry-wharves',piers+sheds.join(''));
  return defs+tag('defs',{},reliefMask)+rect(0,0,1600,900,C.paper)+tag('g',{'clip-path':'url(#map-clip)'},shores);
};
