// Original display capitals. The nominal cap line is 0, baseline 100.
// Outer and inner paths form a single even-odd silhouette.
const glyphs = {
 T:[67,"M0 0H67L66 22Q61 7 44 6H40L39 84Q39 97 48 100H19Q28 96 28 84L27 6H23Q7 7 0 23Z"],
 H:[72,"M1 0H28Q21 4 21 15L20 48Q34 52 52 45L52 16Q53 4 45 0H72Q64 4 64 16L64 82Q64 96 71 100H46Q53 95 53 82L52 52Q34 58 20 54L20 84Q20 96 28 100H0Q8 95 8 83V16Q8 4 1 0Z"],
 E:[54,"M0 0H53L54 19Q47 5 29 5H20L19 45H26Q41 46 44 35V59Q39 49 27 50H19L19 91Q20 95 27 95Q46 96 56 76L53 100H0Q8 96 8 85V15Q8 4 0 0Z"],
 N:[72,"M0 0H20Q35 22 60 75L59 22Q59 5 49 0H72Q64 5 65 22L66 101H59Q34 50 14 25L15 80Q15 95 25 100H0Q9 94 9 81V20Q9 7 0 0Z"],
 I:[26,"M0 0H26Q18 5 18 17L18 81Q18 95 26 100H0Q8 94 8 82V18Q8 5 0 0Z"],
 G:[71,"M63 3Q61 0 59 9Q46 -5 28 2C8 10 -1 32 1 56C3 86 17 103 38 102Q51 102 62 94L69 98L68 63Q68 55 73 51H46Q55 56 55 67L55 88Q51 98 40 97C23 97 15 80 14 57C11 33 17 7 34 5Q54 1 61 29Z"],
 O:[71,"M35 -2C13 -2 1 20 1 51C1 82 12 102 35 102C57 102 70 81 70 50C70 20 58 -1 35 -2ZM32 4C49 1 56 23 57 52C58 80 52 96 39 97C22 99 15 77 14 49C13 25 17 6 32 4Z"],
 R:[68,"M0 0H32C58 0 67 12 66 28Q65 46 44 52C55 59 53 83 70 100L58 100C45 96 43 75 36 62Q31 53 20 54L20 83Q20 95 28 100H0Q8 95 8 83V17Q8 5 0 0ZM20 6V49C42 50 52 41 52 27C52 10 43 4 20 6Z"],
 C:[65,"M60 2Q58 3 56 9Q44 -4 29 1C9 6 -1 30 1 57C3 85 15 102 38 102Q57 102 66 79L61 76Q52 98 37 95C22 92 15 77 14 52C12 27 18 8 31 5Q51 -1 61 29Z"],
 A:[75,"M32 1L43 -2C48 25 56 61 64 85Q68 96 75 100H46Q54 96 51 84L48 70Q31 64 18 73L15 85Q11 96 22 100H0Q7 94 11 82ZM33 20L20 67Q33 60 47 65Z"],
 D:[71,"M0 0H28C55 0 69 16 70 46C72 79 59 100 31 100H0Q8 94 8 82V18Q8 5 0 0ZM20 5L20 87Q20 96 31 95C50 95 57 76 57 53C57 26 50 2 20 5Z"],
};
const escapeXML=s=>s.replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;');
function letters(word,x,y,width,height,color,tracking=4) {
 const advances=Array.from(word,c=>(glyphs[c]||[28])[0]);
 const length=advances.reduce((a,b)=>a+b,0)+tracking*(word.length-1);
 let pen=0,paths='';
 for (const c of word) {
   if(glyphs[c])paths+='<path transform="translate('+pen+' 0)" fill-rule="evenodd" d="'+glyphs[c][1]+'"/>';
   pen+=(glyphs[c]||[28])[0]+tracking;
 }
 return '<g aria-label="'+escapeXML(word)+'" fill="'+color+'" transform="translate('+x+' '+y+') scale('+width/length+' '+height/100+')">'+paths+'</g>';
}
function caption(str,x,y,size,track,fill,anchor='middle') {
 return '<text x="'+x+'" y="'+y+'" font-family="DejaVu Sans" font-size="'+size+'" letter-spacing="'+track+'" fill="'+fill+'" text-anchor="'+anchor+'">'+escapeXML(str)+'</text>';
}
module.exports={letters,caption};
