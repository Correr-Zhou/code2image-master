// Helpers return native SVG geometry in a 1280 by 720 drawing grid.
// Black is full stencil coverage. White cuts reserve paper on that plate.
export const path = d => `<path d="${d}"/>`;
export const group = (name,body) => `<g id="${name}">${body}</g>`;
export const transform = (tx,content) => `<g transform="${tx}">${content}</g>`;
export const place = ([x,y,angle,scale],content) =>
  transform(`translate(${x} ${y}) rotate(${angle}) scale(${scale})`,content);
export const ellipse = (x,y,rx,ry,angle=0) =>
  `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" transform="rotate(${angle} ${x} ${y})"/>`;
export const stroke = (d,w,color='black',extra='') =>
  `<path d="${d}" fill="none" stroke="${color}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${extra}/>`;
export const fill = (paint,marks) => `<g fill="${paint}">${marks}</g>`;
export const reserve = marks => fill('white',marks);
export function anchor([x,y,angle,size],px,py) {
  const t=angle*Math.PI/180;
  return [x+size*(px*Math.cos(t)-py*Math.sin(t)),y+size*(px*Math.sin(t)+py*Math.cos(t))];
}
export function coord(pt) { return pt.map(v=>v.toFixed(3)).join(' '); }
export function label(v,x,y,size,tracking) {
  return `<text x="${x}" y="${y}" font-family="DejaVu Sans" font-size="${size}" letter-spacing="${tracking}">${v}</text>`;
}
// An almost dry patch of the stencil. The two fixed screen angles are relative
// to the shape's local coordinates. Marks within each pattern are paper holes.
export function screen(id,spacing,radius,angle) {
  return `<pattern id="${id}" width="${spacing}" height="${spacing}" patternUnits="userSpaceOnUse" patternTransform="rotate(${angle})"><rect width="${spacing}" height="${spacing}" fill="black"/><circle cx="${spacing/2}" cy="${spacing/2}" r="${radius}" fill="white"/></pattern>`;
}
