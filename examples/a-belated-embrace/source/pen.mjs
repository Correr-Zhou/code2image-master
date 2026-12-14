// Assemble all of the hand-drawn curves into one undashed pen journey.
// Every join uses the actual endpoint of a curve. Returns reuse its Bezier
// controls in reverse order. No hidden connectors or white overpainting.
const count = {M: 2, L: 2, Q: 4, C: 6};
const key = p => p.join(' ');

export function continuousPath(passages, start, finish) {
  const nodes = new Map();
  const arcs = [];
  const incidents = new Map();
  function vertex(point) {
    const id = key(point);
    nodes.set(id, point);
    if (!incidents.has(id)) incidents.set(id, []);
    return id;
  }
  function add(from, to, op, controls, cost) {
    const id = arcs.length;
    arcs.push({from,to,op,controls,cost});
    incidents.get(from).push(id);
    incidents.get(to).push(id);
  }
  for (const [label, data] of passages) {
    const tokens = data.trim().match(/[A-Za-z]|[-+]?(?:\d*\.\d+|\d+)/g);
    let pos = 0, point, op;
    while (pos < tokens.length) {
      if (/^[A-Za-z]$/.test(tokens[pos])) op = tokens[pos++];
      if (!(op in count)) throw new Error('Unknown command in '+label);
      const coords = tokens.slice(pos, pos + count[op]).map(Number);
      if (coords.length !== count[op] || coords.some(v=>!Number.isFinite(v)))
        throw new Error('Invalid curve in '+label);
      pos += count[op];
      const target=coords.slice(-2);
      if (op === 'M') { point=target; vertex(point); op='L'; continue; }
      const controls=coords.slice(0,-2);
      const a=vertex(point), b=vertex(target);
      const via=[point];
      for(let k=0;k<controls.length;k+=2) via.push(controls.slice(k,k+2));
      via.push(target);
      const length=via.slice(1).reduce((sum,q,j)=>sum+Math.hypot(q[0]-via[j][0],q[1]-via[j][1]),0);
      add(a,b,op,controls,length);
      point=target;
    }
  }
  if(!nodes.has(start)||!nodes.has(finish)) throw new Error('Missing pen endpoint');
  const pending=new Set([...nodes.keys()].filter(k=>
    (incidents.get(k).length%2===1)!==(k===start||k===finish)));
  // Balance the junctions with short returns along existing drawn contours.
  while(pending.size) {
    const [first]=pending; pending.delete(first);
    const visited=new Set(), prev=new Map(), dist=new Map([[first,0]]);
    let other;
    while(true) {
      let k, best=Infinity;
      for(const [v,d] of dist) if(!visited.has(v)&&d<best) {k=v;best=d;}
      if(k===undefined) throw new Error('Unconnected contour at '+first);
      if(pending.has(k)){other=k;break;}
      visited.add(k);
      for(const ix of incidents.get(k)){
        const a=arcs[ix]; const end=a.from===k?a.to:a.from;
        if(best+a.cost<(dist.get(end)??Infinity)){
          dist.set(end,best+a.cost);prev.set(end,[k,ix]);
        }
      }
    }
    pending.delete(other);
    while(other!==first){
      const [v,ix]=prev.get(other), a=arcs[ix];
      add(a.from,a.to,a.op,a.controls,a.cost);
      other=v;
    }
  }
  const stack=[{at:start}], walked=new Set(), ordered=[];
  while(stack.length){
    const {at}=stack.at(-1); const available=incidents.get(at);
    while(available.length && walked.has(available.at(-1))) available.pop();
    if(!available.length){ordered.push(stack.pop());continue;}
    const ix=available.pop(),a=arcs[ix],forward=a.from===at;
    walked.add(ix);stack.push({at: forward?a.to:a.from, ix, forward});
  }
  if(walked.size!==arcs.length) throw new Error('Isolated curves found');
  ordered.reverse();
  if(ordered.at(-1).at!==finish) throw new Error('Incorrect pen finish');
  const cmds=['M '+start];
  for(const step of ordered.slice(1)){
    const {op,controls}=arcs[step.ix];
    const c=(!step.forward && op==='C')?[...controls.slice(2),...controls.slice(0,2)]:controls;
    cmds.push(op+' '+[...c,...nodes.get(step.at)].join(' '));
  }
  return cmds.join('\n');
}
