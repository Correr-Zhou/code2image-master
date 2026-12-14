// Original display alphabet. Coordinates are in a 100-unit cap height.
// The terminals swell out from slim uprights, like the lips of the flowers.
const alphabet = {
  N: [69, 'M0 100 Q8 89 8 71 L8 21 Q8 10 0 0 H26 L58 66 V26 Q58 10 49 0 H69 Q63 11 63 26 V100 H47 L13 28 V72 Q13 89 23 100Z'],
  I: [36, 'M0 100 Q9 91 9 78 V22 Q9 8 1 0 H35 Q27 9 27 22 V78 Q27 91 36 100Z'],
  G: [72, 'M64 1 L66 35 C55 19 46 3 34 4 C21 5 20 28 20 51 C20 80 25 97 39 97 C46 97 49 89 49 79 L49 65 Q49 58 40 54 H72 Q66 61 66 68 L66 97 C59 95 52 96 47 98 C16 109 0 84 0 52 C0 22 14 -2 36 0 Q53 0 58 6Z'],
  H: [72, 'M0 100 Q7 90 7 78 V20 Q7 9 0 0 H33 Q25 12 25 21 V46 L47 46 V20 Q47 8 40 0 H72 Q65 10 65 21 V78 Q65 90 72 100 H39 Q47 89 47 78 V52 H25 V78 Q25 91 33 100Z'],
  T: [67, 'M2 0 H65 L67 34 C58 22 47 5 43 5 V78 Q43 93 52 100 H15 Q24 91 24 78 V5 C19 5 9 21 0 35Z'],
  A: [73, 'M0 100 Q8 91 14 73 L36 0 H42 L64 79 Q68 95 73 100 H39 Q47 92 44 81 L41 70 H20 L17 81 Q14 93 24 100Z M22 64 H40 L31.5 32Z'],
  R: [72, 'M0 100 Q7 90 7 79 V21 Q7 7 0 0 H36 C57 0 66 10 66 25 C66 40 57 48 45 51 Q55 53 60 70 C63 81 63 93 72 100 H49 C46 95 43 82 40 72 C37 60 32 54 25 54 V80 Q25 92 33 100Z M25 4 V49 C41 49 47 41 47 26 C47 13 41 4 29 4Z'],
  D: [73, 'M0 100 Q8 91 8 77 V22 Q8 8 0 0 H31 C60 0 72 18 72 47 C72 82 59 100 32 100Z M26 4 V96 H31 C47 96 52 76 52 50 C52 22 47 4 31 4Z'],
  E: [62, 'M0 100 Q7 91 7 80 V20 Q7 9 0 0 H57 L60 29 C48 14 39 4 26 4 V46 Q40 45 47 29 V65 Q37 50 26 50 V96 C41 96 52 82 62 66 L58 100Z'],
};
export function lettering(words,x,top,width,height,tracking=2){
  const chars=[...words];
  const advance=c=>c===' '?23:alphabet[c][0];
  const natural=chars.reduce((s,c)=>s+advance(c),0)+tracking*(chars.length-1);
  let cursor=0;
  const paths=chars.map(c=>{
    const mark=c===' '?'':`<path transform="translate(${cursor})" fill-rule="evenodd" d="${alphabet[c][1]}"/>`;
    cursor+=advance(c)+tracking;
    return mark;
  }).join('');
  return `<g aria-label="${words}" transform="translate(${x} ${top}) scale(${width/natural} ${height/100})">${paths}</g>`;
}
