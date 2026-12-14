// Original lettering. All paths use a 100-unit cap height. Stems and
// hairlines are drawn individually in the display alphabet.
const {path,n}=require('./vector.cjs');
const display={
 A:[74,'M0 100L34 0H42L75 100H61L50 67H16L5 100ZM18 62H48L33 16Z'],
 T:[72,'M0 0H72V5H44V100H28V5H0Z'],
 H:[72,'M0 0H15V64H57V0H72V100H57V69H15V100H0Z'],
 E:[57,'M0 0H57V5H15V61H49V66H15V95H57V100H0Z'],
 D:[75,'M0 0H26C57 0 75 18 75 50S57 100 26 100H0ZM15 5V95H25C49 95 58 79 58 50S49 5 25 5Z'],
 G:[82,'M77 16L73 19C65 10 55 4 42 4C24 4 17 23 17 51C17 78 25 96 43 96C53 96 61 91 65 85V66H41V61H81V94H77L71 89C62 96 53 101 41 101C16 101 0 81 0 51C0 21 17 -1 42 -1C58 -1 70 6 77 16Z'],
 O:[84,'M42 -1C68 -1 84 20 84 50C84 80 68 101 42 101S0 80 0 50C0 20 16 -1 42 -1ZM42 4C24 4 17 25 17 50C17 76 24 96 42 96C60 96 67 76 67 50C67 25 60 4 42 4Z'],
 F:[55,'M0 0H55V5H15V60H47V65H15V100H0Z'],
 S:[67,'M60 16L56 19C50 10 40 4 29 4C17 4 11 11 11 19C11 30 24 36 39 44C55 52 67 60 67 75C67 91 53 101 35 101C19 101 7 94 0 84L4 80C12 91 22 96 35 96C47 96 55 90 55 79C55 69 43 63 28 55C12 47 0 39 0 24C0 10 12 -1 29 -1C43 -1 54 6 60 16Z'],
 K:[72,'M0 0H15V65L64 0H71L40 42L75 100H57L31 54L15 75V100H0Z'],
 Y:[79,'M0 0H17L43 52L71 0H77L46 58V100H30V60Z']
};
// The inscription alphabet uses a single low crossbar and open bowls.
const small={
 A:[68,'M2 100L34 1L66 100M13 69H55'],B:[60,'M3 100V0H27Q53 0 53 23Q53 45 29 46H3M28 46Q59 46 59 73Q59 100 29 100H3'],
 C:[66,'M64 16Q53 0 35 0C14 0 2 21 2 50S14 100 35 100Q53 100 65 84'],
 D:[66,'M3 100V0H21C49 0 64 19 64 50S49 100 21 100Z'],E:[53,'M52 0H3V100H53M3 60H45'],
 F:[50,'M3 100V0H50M3 60H43'],G:[72,'M66 17Q53 0 36 0C15 0 2 21 2 50S15 100 36 100Q57 100 68 87V60H40'],
 H:[63,'M3 0V100M60 0V100M3 60H60'],I:[7,'M3.5 0V100'],J:[49,'M46 0V72Q46 100 24 100Q6 100 2 85'],
 K:[63,'M3 0V100M60 0L3 70M27 41L63 100'],L:[50,'M3 0V100H50'],M:[89,'M3 100V3L44 72L86 3V100'],
 N:[70,'M3 100V2L67 98V0'],O:[73,'M37 0C59 0 71 22 71 50S59 100 37 100S2 78 2 50S15 0 37 0Z'],
 P:[59,'M3 100V0H28Q57 0 57 29Q57 58 28 58H3'],Q:[75,'M37 0C59 0 71 22 71 50S59 100 37 100S2 78 2 50S15 0 37 0ZM45 74L75 104'],
 R:[63,'M3 100V0H28Q57 0 57 28Q57 56 28 56H3M29 56L62 100'],S:[60,'M57 14Q46 0 28 0Q3 0 3 23Q3 38 27 48L38 53Q58 62 58 78Q58 100 30 100Q12 100 1 85'],
 T:[63,'M0 0H63M31.5 0V100'],U:[67,'M3 0V68Q3 100 33 100Q64 100 64 68V0'],V:[66,'M1 0L33 99L65 0'],
 W:[99,'M0 0L25 99L49 27L73 99L98 0'],X:[63,'M0 0L63 100M63 0L0 100'],Y:[65,'M0 0L32.5 53L65 0M32.5 53V100'],Z:[58,'M0 0H57L0 100H58'],
 '1':[32,'M0 18L26 0V100'],'2':[56,'M1 19Q9 0 27 0Q54 0 54 22Q54 33 43 50L2 100H56'],'·':[16,'M8 42a8 8 0 1 0 0 16a8 8 0 1 0 0 -16Z']
};
function lettering(text,x,y,height,color,{face='inscription',tracking=14,align='start',width,weight=7}={}) {
 const isDisplay=face==='display';
 const glyphs=Array.from(text,c => {
   if(c===' ')return [34,'',true];
   const form=isDisplay && display[c] || small[c];
   if(!form)throw new Error('Unsupported drawn glyph: '+c);
   return [form[0],form[1],c==='·' || (isDisplay && Boolean(display[c]))];
 });
 const advance=glyphs.reduce((sum,g)=>sum+g[0]+tracking,0)-tracking;
 const sx=width?width/advance:height/100, sy=height/100;
 const left=align==='middle'?x-advance*sx/2:align==='end'?x-advance*sx:x;
 let pen=0,out='';
 for(const [w,d,solid] of glyphs){
   if(d)out+=path(d,solid?color:'none',`transform="translate(${n(pen)} 0)" fill-rule="evenodd"`+(solid?'':` stroke="${color}" stroke-width="${weight}" stroke-linejoin="round" stroke-linecap="square"`));
   pen+=w+tracking;
 }
 return `<g aria-label="${text}" transform="translate(${n(left)} ${y}) scale(${n(sx)} ${n(sy)})">${out}</g>`;
}
module.exports={lettering};
