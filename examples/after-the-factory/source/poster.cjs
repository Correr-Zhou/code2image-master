// Scene geometry is specified in a 1280 × 720 drawing space.
const {titlePath} = require('./lettering.cjs');

function escapeText(value) {
  return String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
}
function number(value) {
  return Number(value.toFixed(3));
}
function rect(x, y, width, height, color) {
  return `<rect x="${number(x)}" y="${number(y)}" width="${number(width)}" height="${number(height)}" fill="${color}"/>`;
}
function circle(x, y, radius, color) {
  return `<circle cx="${x}" cy="${y}" r="${radius}" fill="${color}"/>`;
}
function type(words, x, y, size, color) {
  return `<text x="${x}" y="${y}" font-family="Liberation Sans" font-weight="700" font-size="${size}" fill="${color}">${escapeText(words)}</text>`;
}
function group(id, shapes) {
  return `<g id="${id}">\n${shapes.join('\n')}\n</g>`;
}

// Draw an invented voice envelope; the syllables and breath gaps are editable.
// A shared baseline stays visible through the breaths and becomes the silence rule.
function voiceTrace(left, stop, center, controls, ink) {
  const { envelope, amplitude, samples } = controls;
  let randomState = controls.seed >>> 0;
  function noise() {
    randomState = (Math.imul(1664525, randomState) + 1013904223) >>> 0;
    return randomState / 4294967296;
  }
  const pitch = (stop - left) / samples;
  const shapes = [rect(left, center - 0.65, stop - left, 1.3, ink)];
  let segment = 0;
  for (let i = 0; i < samples; i++) {
    const t = i / (samples - 1);
    while (segment < envelope.length - 2 && t > envelope[segment + 1][0]) segment++;
    const [x0, a0] = envelope[segment];
    const [x1, a1] = envelope[segment + 1];
    const level = a0 + (a1 - a0) * (t - x0) / (x1 - x0);
    const period = 0.5 + 0.5 * Math.cos(2.71*i + 1.7*Math.sin(17*t));
    const strength = amplitude * level;
    const up = strength * (0.56 + 0.29*period + 0.19*noise());
    const down = strength * (0.64 + 0.23*(1-period) + 0.21*noise());
    const width = i === samples-1 ? pitch : pitch * (0.57 + 0.24*noise());
    shapes.push(rect(left + i*pitch, center - up, width, up + down, ink));
  }
  return shapes.join('\n');
}
function compose(parameters) {
  const {colors, copy, layout, headlines, trace}=parameters;
  const {paper,carbon,vermilion}=colors;
  const {cutX,stripTop,stripBottom,silenceInset,traceStart,traceCenterY}=layout;
  const top=headlines.top, bottom=headlines.bottom;
  const upperWidth=cutX-top.rightInsetFromCut-top.left;
  const upperHeight=stripTop-top.bottomInsetFromStrip-top.top;
  const lowerY=stripBottom+bottom.topInsetFromStrip;
  const leftRegister=cutX+32;
  const planes=group('paper-and-ink-fields',[
    rect(0,0,1280,720,vermilion),
    rect(cutX,0,1280-cutX,stripBottom,carbon),
    rect(0,stripTop,cutX,stripBottom-stripTop,paper)
  ]);
  const headline=group('original-display-lettering',[
    titlePath(copy.top,top.left,top.top,upperWidth,upperHeight,carbon,top.tracking),
    titlePath(copy.bottom,bottom.left,lowerY,bottom.right-bottom.left,bottom.baseline-lowerY,carbon,bottom.tracking)
  ]);
  const logistics=group('date-and-venue',[
    rect(leftRegister,33,1280-silenceInset-leftRegister,1.8,paper),
    circle(leftRegister+15,81,14,vermilion),
    type(copy.date,leftRegister+43,95,42,paper),
    type(copy.venue,leftRegister+43,146,36,paper)
  ]);
  const subtitle=group('exhibition-subtitle',copy.subtitleLines.map(
    (line,index)=>type(line,layout.subtitleX,stripTop+50+46*index,layout.subtitleSize,carbon)
  ));
  const signal=group('voice-and-silence',[
    voiceTrace(traceStart,cutX,traceCenterY,trace,carbon),
    rect(cutX,traceCenterY-1,1280-silenceInset-cutX,3,paper)
  ]);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 1280 720" role="img" aria-labelledby="title desc">
<title id="title">${escapeText(copy.top+' '+copy.bottom)}</title>
<desc id="desc">${escapeText(copy.subtitleLines.join(' ')+'. '+copy.date+'. '+copy.venue+'.')}</desc>
${[planes,headline,logistics,subtitle,signal].join('\n')}
</svg>\n`;
}
module.exports={compose};
