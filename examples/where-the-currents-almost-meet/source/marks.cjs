// Editorial thinning at a fraction of a display pixel. Seed/field geometry stays
// analytic, so a smaller tolerance or sampling step can be used for enlarged prints.
function simplify(points,epsilon=0.055) {
  if(points.length<6) return points;
  const endpoints=new Uint8Array(points.length);
  endpoints[0]=1;
  endpoints[points.length-1]=1;
  const stack=[[0,points.length-1]];
  while(stack.length){
    const [first,last]=stack.pop();
    const [x,y]=points[first];
    const dx=points[last][0]-x,dy=points[last][1]-y,d2=dx*dx+dy*dy;
    let best=epsilon*epsilon, split=first;
    for(let i=first+1;i<last;i++){
      const ax=points[i][0]-x,ay=points[i][1]-y;
      const t=d2?Math.min(1,Math.max(0,(ax*dx+ay*dy)/d2)):0;
      const d=(ax-t*dx)**2+(ay-t*dy)**2;
      if(d>best){best=d;split=i;}
    }
    if(split>first){
      endpoints[split]=1;
      stack.push([first,split],[split,last]);
    }
  }
  return points.filter((p,i)=>endpoints[i]);
}

const point=p=>p[0].toFixed(2)+','+p[1].toFixed(2);
function hairline(points,colour,width) {
  return '<path d="M'+simplify(points).map(point).join('L')+'" fill="none" stroke="'+colour+'" stroke-width="'+width.toFixed(3)+'"/>';
}

// Two continuous edges of a deposited trace. A short crest near the head
// and a longer thinning tail make the particle's travel direction visible.
function filament(points,colour,width,outer=false) {
  let left=[], right=[], len=points.length;
  for(let i=0;i<len;i++) {
    const previous=points[Math.max(0,i-1)],next=points[Math.min(len-1,i+1)];
    const dx=next[0]-previous[0],dy=next[1]-previous[1];
    const length=Math.hypot(dx,dy)||1, u=i/(len-1);
    const taper=outer? Math.min(1,u*5.5) : Math.pow(Math.max(0,Math.sin(Math.PI*Math.pow(u,1.45))),0.76);
    const w=width*taper/2;
    const nx=-dy/length*w, ny=dx/length*w;
    left.push([points[i][0]+nx,points[i][1]+ny]);
    right.push([points[i][0]-nx,points[i][1]-ny]);
  }
  const border=simplify(left,0.035).concat(simplify(right,0.035).reverse());
  return '<path fill="'+colour+'" d="M'+border.map(point).join('L')+'Z"/>';
}
module.exports={hairline,filament};
