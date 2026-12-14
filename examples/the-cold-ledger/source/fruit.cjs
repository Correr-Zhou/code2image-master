const {curve,group} = require('./vector.cjs');

// Original flat printer's mark. The contours and cuts stay independent of plot geometry.
function orchardMark(p) {
  const dark=p.ink, paper=p.ground;
  const cut=d=>curve(d,paper);
  const pen=(d,w=1)=>curve(d,'none',{'stroke':dark,'stroke-width':w,'stroke-linecap':'round'});
  let whole=curve('M55 18 C64 13 72 19 74 30 C77 42 79 47 91 56 C104 67 107 83 99 94 C91 106 76 108 63 105 C50 109 34 106 25 99 C12 88 12 73 21 59 C28 48 41 42 46 29 C48 23 51 19 55 18Z',dark);
  whole+=curve('M58 21 C61 12 59 4 60 1 L65 0 C68 7 63 15 63 21Z',dark);
  whole+=curve('M59 13 C48 14 38 14 27 8 C20 3 13 3 8 2 C20 -5 31 -4 40 0 C49 4 52 8 59 13Z',dark);
  whole+=cut('M18 2 Q36 1 54 12 Q38 5 18 2Z');
  whole+=cut('M55 24 C56 21 59 20 63 21 Q60 23 55 24Z');
  // Sweeping reserved ribbons climb the left flank, spreading near the shoulder.
  [
    'M47 34 Q46 44 32 56 Q20 70 21 80 C17 70 23 59 30 52 Q42 42 47 34Z',
    'M45 43 Q39 51 30 63 Q21 76 24 87 C19 80 23 68 29 60 Q36 51 45 43Z',
    'M42 51 C31 64 24 79 28 93 C21 85 29 64 42 51Z',
    'M37 62 Q28 82 33 96 Q25 85 37 62Z',
    'M32 78 Q31 91 38 98 Q30 94 32 78Z',
    'M38 91 Q42 99 49 100 Q40 101 38 91Z',
    'M76 43 Q81 52 88 57 Q84 55 80 52Z',
    'M93 65 Q100 71 99 80 Q98 72 93 65Z',
    'M82 100 Q89 97 93 92 Q89 99 82 100Z'
  ].forEach(d=>whole+=cut(d));
  [[46,54,2],[53,45,1.7],[48,61,1.3],[38,69,1.7],[40,74,1.4],[51,51,1.3],[34,78,1.4],[43,65,1.1],[61,31,1.4],[65,29,1.2],[70,93,1.9],[76,90,1.4],[84,85,1.2]].forEach(([x,y,s])=>whole+=cut(`M${x},${y} q${s*.45},${-s} ${s*1.4},${-s} q${s*.15},${s*.85} ${-s*1.4},${s}Z`));
  whole=group('whole-pear',whole,'rotate(-9 62 68)');

  // A cut half leans against the whole pear. A dark rind leaves its cut plane open.
  let half=curve('M108 40 C111 35 117 34 121 39 C126 45 125 55 129 63 C133 71 141 80 142 88 C143 99 132 107 121 107 C113 108 107 104 101 105 C92 104 84 98 84 88 C82 79 89 72 96 63 C102 54 102 45 108 40Z',paper,{stroke:dark,'stroke-width':3.5});
  half+=curve('M114 38 Q115 29 122 25 L125 27 Q119 32 117 39Z',dark);
  half+=pen('M109 43 C105 51 104 60 98 68 C89 79 85 87 90 96 C95 103 105 103 111 102',1.15);
  half+=pen('M121 44 C121 57 126 69 132 77 C140 86 139 96 129 101',1.0);
  half+=pen('M113 43 C110 56 110 68 107 76 C104 83 104 94 110 101',.75);
  half+=pen('M116 44 C114 57 115 69 119 76 C124 84 123 90 116 99',.68);
  half+=curve('M108 78 C104 78 100 82 101 85 C103 88 108 86 109 82 C109 80 109 79 108 78Z',dark);
  half+=curve('M115 76 C116 80 120 85 123 84 C125 81 121 75 117 75Z',dark);
  half+=pen('M108 97 Q112 101 118 100 M108 102 L111 103 M116 103 L119 102',.9);
  [[92,88],[95,80],[98,94],[127,87],[130,93],[122,92],[105,66],[118,60],[101,72],[126,78],[94,92],[110,51]].forEach(([x,y])=>half+=pen(`M${x} ${y} l1.2 -1.7`,.8));
  return group('orchard-imprint',whole+group('pear-section',half),'translate(1089 55) scale('+p.fruitScale+')');
}
module.exports={orchardMark};
