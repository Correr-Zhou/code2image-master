// Layout of the selected fold sequence. Coordinates are half the delivered pixel dimensions.
const {water}=require('./water');
const d=require('./native'),g=require('./geometry'),f=require('./figures'),l=require('./layout');
const {s,S,I,M,tx,bx,Ln,group,P,pathD,arr,tip,circle,dashed}=d;
const C=s.accent,ink=s.ink,pp=s.paper,rv=s.reverse;
const number=(x,y,n)=>tx(x,y,String(n).padStart(2,'0'),15,C,M);
const tag=(x,y,t,size=9.1)=>tx(x,y,t,size,'#425f61',M,'text-anchor="middle"');
const crease=(x1,y1,x2,y2)=>Ln(x1,y1,x2,y2,C,1.25,dashed);
const mark=(x,y,solid=true,sz=2.1)=>'<circle cx="'+x+'" cy="'+y+'" r="'+sz+'" fill="'+(solid?C:s.paper)+'" stroke="'+C+'" stroke-width=".9"/>';
const go=(a,b,y=0)=>Ln(a,y,b-1,y,s.muted,.95)+tip(b,y,0,4,s.muted);
const turn=(x,y)=>group(x,y,1,arr(-7,3,-7,-6,4,-6,4.1)+arr(7,-3,7,6,-4,6,4.1));
function reflectedBrim(x,y,k,state){
 const t=-29,b=15,w=44,strip=w*(s.sheetRatio-1);
 let o='';
 const peak=[[0,t],[w,b],[-w,b]];
 if(state===0||state===1)o+=P([[-w,b],[w,b],[w,b+strip],[-w,b+strip]],state===1?rv:pp);
 o+=P(peak,pp);
 if(state===0)o+=P([[-w,b],[0,t],[0,b]],rv,ink,.75)+P([[0,t],[w,b],[0,b]],rv,ink,.75);
 if(state===1)o+=P([[-w,b],[-w+strip,b-strip],[-w+strip,b]],rv)+P([[w,b],[w-strip,b-strip],[w-strip,b]],rv);
 if(state===2)o+=P([[-w,b],[-w,b-strip],[w,b-strip],[w,b]],rv)+Ln(-w+strip,b-strip,-w,b,ink,.75)+Ln(w-strip,b-strip,w,b,ink,.75);
 if(state===3||state===4){
 o+=P([[-w,b],[-w+strip,b-strip],[w-strip,b-strip],[w,b]],rv);
 if(state===3)for(const sign of [-1,1]){
 const X=sign*w,inner=sign*(w-strip);
 o+=P([[X,b],[X,b-strip],[inner,b-strip]],pp,ink,.85)+crease(inner,b-strip,X,b);
 o+=arr(X,b-strip+2,X+sign*11,b+1,inner+sign*1.5,b+1,5.8);
 }
 }
 if(state===0||state===1)o+=crease(-w,b,w,b)+arr(-8,b+strip-3,9,b,-7,b-strip+3,5);
 return group(x,y,k,o);
}
function pocketState(cx,cy,k,cam,small,detail){
 const src=g.pocket(.54,-85),camera=g.camera(...cam),proj=p=>{const v=camera.project(p);return [v[0]*k+cx,v[1]*k+cy]};
 const q=src.rim.map(proj),a=proj(src.top);
 // A rolled paper edge around the cavity darkens into its collapsed apex.
 let o='',ids=[0,1,2,3].sort((i,j)=>{const de=h=>camera.project(src.rim[h])[2]+camera.project(src.rim[(h+1)%4])[2];return de(i)-de(j)});
 const tones=['#74989b','#b0c8c2','#dce3d4','#789b99'];
 for(const i of ids){const j=(i+1)%4,clip='inside'+Math.round(cx)+'_'+Math.round(k)+'_'+i;
 const deep=[a[0],a[1]];
 const u=g.lerp(q[i],deep,.105),v=g.lerp(q[j],deep,.105);
 o+=P([q[i],q[j],deep],tones[i],ink,.7);
 if(detail){
 o+='<defs><clipPath id="'+clip+'"><polygon points="'+d.pts([q[i],q[j],deep])+'"/></clipPath></defs><g clip-path="url(#'+clip+')">';
 for(let h=0;h<13;h++){const p=g.lerp(q[i],q[j],h/12);const st=g.lerp(p,deep,.48+(h%3)*.045);o+=Ln(st[0],st[1],deep[0],deep[1],s.ink,.38,'opacity=".45"')}
 o+='</g>';
 }
 o+=P([q[i],q[j],v,u],i===0||i===3?pp:rv,ink,.65);
 }
 // The two old side corners coincide in the bottom point of the pressed diamond.
 [q[0],q[2]].forEach((p,i)=>{if(!small)o+=mark(p[0],p[1],i===0,2.4);const dir=i===0?1:-1;o+=arr(p[0]+3*dir,p[1]+5,p[0]+7*dir,p[1]+17,p[0]+18*dir,p[1]+20,4.8)});
 if(small){
 const left=g.lerp(a,q[0],.061),right=g.lerp(a,q[2],.17);
 o+=mark(left[0],left[1],true,1.9)+mark(right[0],right[1],false,1.9);
 }
 return o;
}
function sq(x,y,k,points='lower',detail=false){
 let o=f.diamond(0,0,1,points==='upper');
 if(points==='lower')o+=mark(-1.8,32.3,true,2)+mark(1.8,32.3,false,2);
 if(points==='upper'){
 o+=P([[0,-34],[-5.5,-31],[-3,-4],[0,0]],pp,ink,.75)+P([[0,-34],[5.5,-31],[3,-7],[0,-3]],rv,ink,.75)+mark(-4.4,-31.5,true,2.3)+mark(4.6,-31.2,false,2.3);
 }
 return group(x,y,k,o);
}
function figure(n,cam,detail){
 if(n===1)return group(0,-3,1.28,f.action(1));
 if(n===2){let o=P([[-46,-32],[46,-32],[46,32],[-46,32]],rv)+P([[-46,-34],[46,-34],[46,29],[-46,29]],pp)+crease(0,-33,0,29);
 o+=arr(-34,-7,-3,-34,32,-8,5.6)+arr(31,1,0,16,-32,1,5.2);return group(0,-3,1.16,o)}
 if(n===3){let art=f.action(3);
 if(detail){for(const side of [-1,1])for(let j=0;j<6;j++){
 const xx=side*(4.5+j*5.9), yy=-31+Math.abs(xx);
 art+=Ln(xx,yy+1.8,xx*.84,yy+5.4,s.muted,.34);
 } }
 return group(0,-3,1.21,art);
 }
 if(n===4){return reflectedBrim(-140,0,.73,0)+go(-103,-92)+reflectedBrim(-49,0,.77,3)+turn(2,2)+reflectedBrim(47,0,.70,1)+go(83,96)+reflectedBrim(126,0,.57,4)+tag(-140,45,'LIFT',10.2)+tag(-49,45,'WRAP TABS',10.2)+tag(47,45,'REVERSE',10.2)+tag(126,45,'HAT',10.2)}
 if(n===5||n===7){const rate=n===5?1:.84;
 return pocketState(-48,-3,43*rate,cam,n===7,detail)+go(-2,13,0)+sq(49,-1,.92*rate,n===5?'lower':'upper',detail)+tag(-48,53,'OPEN BASE')+tag(49,53,'FLATTEN')}
 if(n===6){
 let o=sq(-55,0,.88,'lower')+crease(-84,0,-26,0)+arr(-51,23,-31,0,-51,-23,5);
 o+=turn(-11,0);
 o+=P([[26,-25],[51,0],[26,25],[1,0]],rv)+mark(26,24,false,2.15)+crease(1,0,51,0)+arr(27,21,45,-2,27,-21,4.7)+go(58,66)+f.simpleTri(85,1,.43)+mark(83.1,-8.6,true,1.8)+mark(87.3,-8.7,false,1.8);
 return o+tag(-55,53,'FRONT')+tag(29,53,'REVERSE');
 }
 if(n===8)return group(0,0,1.18,f.action(8)+mark(10,-31,false,2.65))+tag(0,53,'PULL OUT');
}
const copy=[
 ['Fold in half',['Fold the top short edge down to the','bottom. Keep the fold at the top.']],
 ['Mark the middle',['Fold left to right, crease, then reopen','to the half-sheet.']],
 ['Bring corners in',['Fold both top corners down until the','top edges meet at the centre.']],
 ['Raise both strips',['Fold the front strip up. Wrap its tabs behind the sloping sides.','Turn over. Lift the other strip and wrap its tabs the same way.']],
 ['Open the hat',['Open the base. Bring the two','marked side corners together','and press the diamond flat.']],
 ['Lift the tips',['Fold the front bottom tip up to','the top. Turn over and fold the','other tip up.']],
 ['Open again',['Open the triangle’s base. Bring','its side corners together and','flatten into a smaller diamond.']],
 ['Pull apart',['Pinch one loose top tip in','each hand. Pull the tips','out to opposite sides.']]
];
function built(cam=s.camera,detail=false){
 let o=bx(0,0,1280,720,s.page);
 o+=l.mono(37,27,'PAPER FOLDING',10,s.ink)+tx(34,97,s.title,75,s.ink,s.titleFont);
 o+=tx(638,47,'Start with one A4 or US Letter sheet.',22,s.ink,I,'font-style="italic"')+tx(640,72,'Portrait orientation  /  no cuts or glue',12,s.muted);
 o+=group(641,96,1,crease(0,-3,20,-3)+tx(26,0,'Fold line',10)+arr(89,-3,99,-10,109,-3,4)+tx(117,0,'Move paper',10)+mark(212,-3)+mark(219,-3,false)+tx(228,0,'Tracked corners',10));
 o+=Ln(36,118,1244,118,s.ink,1.25);
 const upp=[36,317,595,865],lo=[36,275,499,726];
 for(let n=1;n<9;n++){
 const top=n<=4,y=top?147:411,x=top?upp[n-1]:lo[n-5],w=top?[250,247,246,363][n-1]:[216,201,204,177][n-5];
 o+=number(x,y,n)+tx(x+32,y+1,copy[n-1][0],23,s.ink,I);
 let fx=x+w/2,fy=y+(top?69:78);o+=group(fx,fy,s.figureScale,figure(n,cam,detail));
 copy[n-1][1].forEach((z,i)=>o+=tx(x,y+(top?142:170)+i*18,z,13.2));
 }
 o+=Ln(36,352,1244,352,s.ink,1.1);
 const x=926,y=373,w=319,h=313,bx0=x+157,by=544,scale=103;
 o+=bx(x,y,w,h,s.water)+l.mono(x+20,y+28,'FINISHED FORM',10,'#c5d8d0')+l.serif(x+19,y+65,'The open hull',33,s.paper,'font-style="italic"');
 o+=detail?water(cam,bx0,by,scale,[x+8,by-33,w-16,105]):l.sea(x+5,by+5,w-10,90,true,false);
 const boat=d.model(g.boat(),cam,bx0,by,scale,'boat',detail);o+=boat.out;
 for(const i of [0,2]){const p=boat.aperture[i];o+=mark(p[0],p[1],i===0,2.4)};
 o+=Ln(x+19,625,x+w-19,625,'#acc5ba',.7)+tx(x+19,650,'Spread the base until the hull',13.5,s.paper)+tx(x+19,668,'stands upright.',13.5,s.paper);
 return d.doc(1280,720,o);
}
module.exports={built,pocketState,figure};
