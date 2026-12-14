// Run from any directory: node render.cjs output.png [editable-copy.svg]
const fs = require('node:fs');
const { fontPath } = require('./font-assets.cjs');
const { Resvg } = require('@resvg/resvg-js');
const data = require('./parameters.json');
const { lamp, town } = require('./drawing.cjs');
const c = data.palette;
const total = data.streetlightsPerDistrict;
const value = data.streetlightsPerSymbol;
const cells = total / value;
const neighborhoods = data.neighborhoods;

if (!Number.isInteger(cells) || cells < 2 || neighborhoods.length !== 3) {
  throw new Error('Use three districts and a total divisible by the symbol value.');
}
for (const district of neighborhoods) {
  if (district.converted < 0 || district.converted > total || district.converted % value !== 0) {
    throw new Error('The converted count must be a whole number of symbols within the total.');
  }
}

const xml = s => String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const rule = (x1,y,x2,color,width=1) => '<path d="M'+x1+' '+y+'H'+x2+'" fill="none" stroke="'+color+'" stroke-width="'+width+'"/>';
function type(x,y,s,size,color,face='regular',anchor='start',tracking=0) {
  const italic=face==='italic';
  return '<text x="'+x+'" y="'+y+'" fill="'+color+'" font-family="Liberation '+(italic?'Serif':'Sans')+'" font-size="'+size+'" font-weight="'+(face==='bold'?700:400)+'" font-style="'+(italic?'italic':'normal')+'" text-anchor="'+anchor+'" letter-spacing="'+tracking+'">'+xml(s)+'</text>';
}
function useLamp(x,y,scale,shielded) {
  return '<use xlink:href="#lamp-'+(shielded?'shielded':'unshielded')+'" transform="translate('+x+' '+y+') scale('+scale+')"/>';
}

const headline = [
  type(54,41,data.town.toUpperCase()+'  /  PUBLIC LIGHTING SURVEY',13,c.secondary,'bold','start',1.15),
  type(50,115,data.title[0],82,c.paper,'bold','start',-1.8),
  type(53,192,data.title[1],94,c.shield,'italic','start',-1.4),
  type(321,155,data.intro[0],20,c.paper), type(321,180,data.intro[1],20,c.paper),
].join('\n');
const key = [
  rule(53,234,1227,c.secondary,.8),
  type(54,270,'ONE SYMBOL = '+value+' STREETLIGHTS',14,c.paper,'bold','start',.30),
  useLamp(344,259,.65,true), type(372,270,'Shielded',17,c.shield),
  useLamp(500,259,.65,false), type(528,270,'Unshielded',17,c.unshielded),
  type(1227,270,total+' LIGHTS PER NEIGHBORHOOD',14,c.secondary,'bold','end',.40)
].join('\n');

const rowArtwork = neighborhoods.map((district,r) => {
  const y=349+r*110;
  const active = district.converted/value;
  // The same cells and half-row interval are used on every street.
  const start=380, end=1186, middleGap=14;
  const step=(end-start-middleGap)/(cells-1);
  const marks=Array.from({length:cells},(_,i)=>useLamp(start+i*step+(i>=Math.ceil(cells/2)?middleGap:0),y-5,1.45,i<active)).join('\n');
  return '<g id="district-'+(r+1)+'"><title>'+xml(district.name)+'</title>'
    +rule(53,y-47,1227,c.line,.85)
    +type(54,y-2,district.name,33,c.paper,'bold','start',-.45)
    +type(55,y+26,district.converted+' shielded',20,c.shield)
    +marks+'</g>';
}).join('\n');
const caption=[
  rule(53,632,1227,c.secondary,.85),
  type(54,678,'Illustrative figures for the fictional town of '+data.town+'.',17,c.secondary),
  type(1227,678,'CONVERSION STATUS AT THE REPORTING DATE',13,c.secondary,'bold','end',.55)
].join('\n');

const svg = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="2560" height="1440" viewBox="0 0 1280 720">'+
  '<title>'+xml(data.title.join(' '))+'</title>'+
  '<defs><g id="lamp-shielded">'+lamp(c,true)+'</g><g id="lamp-unshielded">'+lamp(c,false)+'</g></defs>'+
  '<rect width="1280" height="720" fill="'+c.ground+'"/>'+
  '<g id="bellwether-at-night">'+town(c)+'</g><g id="heading">'+headline+'</g>'+
  '<g id="key">'+key+'</g><g id="streetlight-counts">'+rowArtwork+'</g><g id="caption">'+caption+'</g></svg>';
const fontFiles=['LiberationSans-Regular.ttf','LiberationSans-Bold.ttf','LiberationSerif-Italic.ttf'].map(n=>fontPath('fonts/'+n));
const output=process.argv[2] || 'rendered.png';
fs.writeFileSync(output,new Resvg(svg,{font:{fontFiles,loadSystemFonts:false}}).render().asPng());
if (process.argv[3]) fs.writeFileSync(process.argv[3],svg+'\n');

