// Geometric screen-print vocabulary. Artwork is drawn in a 1280 × 720 viewBox.
const fill = (d,color,extra='') => '<path d="'+d+'" fill="'+color+'" '+extra+'/>';
const stroke = (d,color,width,extra='') => '<path d="'+d+'" fill="none" stroke="'+color+'" stroke-width="'+width+'" '+extra+'/>';
const circle = (x,y,r,color) => '<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+color+'"/>';
const rectangle = (x,y,w,h,color) => '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+color+'"/>';
const wrap = (id,parts) => '<g id="'+id+'">'+parts.join('\n')+'</g>';

function lamp(c, shielded) {
  const body = shielded ? c.shield : c.unshielded;
  // Shared anchors: foot at -12/35, bracket turn at -12/-9, lamp center at 6/-6.
  const pole=fill('M-17 35V32.6L-14.2 31.6L-13.6 0Q-13.4 -10.8 -2.5 -11.3L4.5 -11.3Q8.1 -11.3 8.1 -7.8V-5.8H5.5V-7.5H-1.9Q-9.6 -7.5 -9.6 .4L-9 31.6L-5.6 32.6V35Z',body);
  if (shielded) {
    const beam=fill('M.5 2.7H13L21 25H-7.3Z',c.beam);
    const cuts=[];
    for (const [y,h] of [[13,.7],[16,.85],[19,1.15],[22,1.4],[24.7,1.6]]) {
      const left=.5-(y-2.7)*7.8/22.3, right=13+(y-2.7)*8/22.3;
      cuts.push(fill('M'+left+' '+y+'H'+right+'l.6 '+h+'H'+(left-.6)+'Z',c.ground));
    }
    const shield=fill('M-3.1 -.7L-.9 -3.6Q1.3 -6.9 6.3 -7.1Q12 -7.1 14.1 -3.7L16.8 -.7V.4H-3.1Z',body);
    return [beam,...cuts,pole,shield,fill('M-.8 1.4H14.6L13.2 2.8H.9Z',c.paper),stroke('M-3.5 27.1H17.6',c.shield,.8)].join('');
  }
  // Five pointed flood rays have the same center as the old globe.
  const rays=[];
  for(const i of [-2,-1,0,1,2]){
    const a=i*.52, sx=Math.sin(a), cy=Math.cos(a);
    const r=9.1, reach=i===0?22:Math.abs(i)===1?20.8:18.8, w=1.45;
    rays.push(fill('M'+(6.4+sx*r-cy*.55)+' '+(-2.2-cy*r-sx*.55)
      +'L'+(6.4+sx*reach-cy*w)+' '+(-2.2-cy*reach-sx*w)
      +'L'+(6.4+sx*(reach+.7)+cy*.45)+' '+(-2.2-cy*(reach+.7)+sx*.45)
      +'L'+(6.4+sx*r+cy*.65)+' '+(-2.2-cy*r+sx*.65)+'Z',body));
  }
  const globe=fill('M.2 -5.4Q1.9 -8.1 6.5 -8.1Q11.7 -8.1 13.2 -3.8Q14.9 .9 10.8 4.3Q9.2 5.9 8.9 7.4H4.1Q4.1 5.9 2.5 4.4Q-1.6 1 .2 -5.4Z',body);
  return [...rays,pole,globe,stroke('M3.8 8.9H9.1',body,1.2),stroke('M2.1 -.7Q1.9 -4.5 5.4 -5.4',c.paper,.85)].join('');
}

function star(x,y,r,color) {
  return fill('M'+x+' '+(y-r)+'q.3 '+(r-.5)+' '+r+' '+r+'q-'+(r-.4)+' .3 -'+r+' '+r+'q-.4 -'+(r-.4)+' -'+r+' -'+r+'q'+(r-.4)+' -.3 '+r+' -'+r+'Z',color);
}

function town(c) {
  const parts=[];
  // Thin passages at the sky, hill and river edges progressively join the page ground.
  parts.push('<defs><clipPath id="far-bank"><path d="M409 232Q508 185 612 140Q691 112 766 127Q845 145 916 126Q997 106 1061 127Q1142 146 1230 125L1280 123V232Z"/></clipPath></defs>');
  const sky=[];
  const starMap=[[470,63,2.7],[529,38,1.1],[567,96,1.9],[599,48,4.8],[642,64,1],[697,28,1.3],[722,82,2.4],[768,47,4.1],[790,93,1.4],[843,25,2.7],[856,56,1.2],[875,76,1.1],[914,45,3.7],[952,20,1.3],[982,84,2.0],[1034,33,1.1],[1125,32,3.6],[1157,74,1.2],[1196,54,4.8],[1215,35,1.1],[1260,30,2.6],[1236,91,1.4]];
  for (const [x,y,r] of starMap) sky.push(r>2?star(x,y,r,c.secondary):circle(x,y,r*.7,c.secondary));
  sky.push(fill('M1068 37A42 42 0 1 1 1018 96A38.3 38.3 0 0 0 1068 37Z',c.paper));
  sky.push(stroke('M1085 49A45.5 45.5 0 0 1 1031.7 117.3',c.water,.85));
  // Quiet, nearly level cloud wisps counter the vertical beat of the stacks below.
  sky.push(stroke('M611 100q48 -6 77 -3t58 1m66 -21q35 -4 56 -1m266 15q39 -3 74 -1',c.far,1.1));
  parts.push(wrap('sky',sky));
  const hills=[fill('M409 232Q508 185 612 140Q691 112 766 127Q845 145 916 126Q997 106 1061 127Q1142 146 1230 125L1280 123V232Z',c.far)];
  for(let i=0;i<16;i++){
    const y=142+i*3.5;
    hills.push(stroke('M442 '+(y+47)+'Q581 '+(y-20)+' 693 '+(y-26)+'T932 '+(y-18)+'T1145 '+(y-9)+'T1320 '+(y-20),c.ground,.65,'clip-path="url(#far-bank)"'));
  }
  parts.push(wrap('distant-contours',hills));
  const buildings=[];
  // Houses and a tower stand on the crest of North Hill.
  buildings.push(fill('M484 226Q550 192 589 186T666 164T763 159T853 174T940 166T1045 169T1166 170T1280 161V221Q1115 212 1007 215T754 213T484 226Z',c.middle));
  function house(x,y,w,h,windows){
    buildings.push(fill('M'+x+' '+y+'v-'+h+'l'+(w*.52)+' -'+(h*.67)+'l'+(w*.48)+' '+(h*.67)+'v'+h+'Z',c.middle));
    buildings.push(stroke('M'+(x+1)+' '+(y-h+.3)+'l'+(w*.48)+' -'+(h*.61),c.shore,.85));
    for(let k=0;k<windows;k++)buildings.push(rectangle(x+3.5+k*4.2,y-h+3,1.7,3,c.water));
  }
  house(591,184,16,9,2);house(610,178,22,11,3);house(641,175,20,14,3);
  house(663,169,19,12,2);house(687,167,24,13,3);house(724,166,22,12,3);
  buildings.push(fill('M749 163V137H753V128L757 115L761 128V137H765V161Z',c.middle));
  buildings.push(stroke('M757 129V137M754 143V148M760 143V148',c.water,1.35));
  house(771,164,23,15,3); house(798,169,17,12,2);
  // Sawtooth north-light roof, tapered smokestacks and a barrel water tower.
  buildings.push(fill('M842 172V155L858 147V156L876 147V156L894 147V156L911 147V172Z',c.middle));
  buildings.push(fill('M905 168L908 123H914L916 168ZM931 167L934.5 104H942L946 167Z',c.middle));
  buildings.push(rectangle(932.6,102.4,11,2.5,c.shore),rectangle(907,121.6,8.5,2,c.shore));
  for(const x of [851,861,871,881,891,901]) buildings.push(rectangle(x,160,3.6,4.5,c.water));
  buildings.push(fill('M966 171V148L982 137L1000 148V171Z',c.middle));
  buildings.push(stroke('M970 149L982 140L996 149',c.shore,1.1));
  buildings.push(fill('M1048 136Q1060 119 1073 136L1071 138H1050ZM1051 139H1070V151Q1061 155 1052 151Z',c.middle));
  buildings.push(stroke('M1055 152L1050 170M1066 152L1072 171M1054 157L1069 167M1068 156L1052 167',c.middle,1.4));
  buildings.push(stroke('M1054 143H1068M1054 147H1068',c.shore,.95));
  house(1102,171,23,14,3);house(1143,171,24,10,2);house(1175,168,21,13,3);
  // Thin jib of a dock crane and the slung cargo hook project above the quay.
  buildings.push(stroke('M1210 166V141L1238 126L1240 128L1211 148M1211 141L1202 135V143L1210 146M1238 128V140q-2 2 -3 0',c.shore,1.5));
  parts.push(wrap('district-silhouettes',buildings));
  const shore=[fill('M443 231Q551 207 640 210Q722 215 788 207Q888 196 979 200Q1071 210 1132 202Q1209 195 1280 195V209Q1191 204 1115 213Q1044 220 969 210Q877 206 795 218T639 219Q554 216 443 231Z',c.shore)];
  // The holes of the embankment viaduct reveal the far bank and open water.
  let arches='M617 193Q698 187 795 189V210Q705 215 617 209Z ';
  for(let i=0;i<9;i++){const x=625+i*18.3, y=208.5-Math.sin(i*.32)*1.9;
    arches+='M'+x+' '+(y+3)+'V'+(y-4.4)+'q0 -8.5 6.6 -8.6q6.9 0 6.9 8.6v7.4Z ';}
  shore.push(fill(arches,c.shore,'fill-rule="evenodd"'));
  shore.push(stroke('M617 191Q698 185 795 187',c.water,1.2));
  shore.push(fill('M869 196H941L934 200H882Z',c.middle));
  shore.push(fill('M886 195V191H898V188H905V195Z',c.middle));
  for(let j=0;j<5;j++){
    const start=449+j*17, y=226+j*1.3;
    shore.push(stroke('M'+start+' '+y+'Q561 '+(y-13)+' 638 '+(y-8)+'T795 '+(y-10.5)+'T982 '+(y-13)+'T1147 '+(y-10)+'T1291 '+(y-13),j===0?c.water:c.middle,j%2?.7:1.0));
  }
  parts.push(wrap('quay-and-viaduct',shore));
  return parts.join('\n');
}
module.exports={lamp,town};

