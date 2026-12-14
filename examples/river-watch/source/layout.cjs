// All three data regions use this same local-time scale on a 1280 × 720 artboard.
const { first, last } = require('./graphics.cjs');
const layout = {
  margin: 40, headerHeight: 112, plotLeft: 150, plotRight: 1038,
  plotBottom: 437, lagY: 154, durationRule: 478, durationRows: [536, 568],
  logTop: 603, logRows: [670, 695], minimumStage: 1, pixelsPerMetre: 82
};
const x = hour => layout.plotLeft + (hour-first)*(layout.plotRight-layout.plotLeft)/(last-first);
const y = stage => layout.plotBottom - (stage-layout.minimumStage)*layout.pixelsPerMetre;
const points = s => s.stage.map((v,i)=>[x(s.time(i)),y(v)]);
function capPolygons(s) {
  return s.spans.map(([start,end]) => {
    const samples = s.stage.flatMap((v,i) => {
      const h=s.time(i);
      return h>=start && h<=end ? [[x(h),y(v)]] : [];
    });
    return [[x(start),y(s.alert)], ...samples, [x(end),y(s.alert)]];
  });
}
module.exports = {layout,x,y,points,capPolygons};
