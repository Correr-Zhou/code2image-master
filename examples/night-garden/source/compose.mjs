// Regenerate the two editable vector separations after editing the drawing.
import {readFileSync,realpathSync,writeFileSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {lettering} from './lettering.mjs';
import {screen,path,stroke,group,label} from './shapes.mjs';
import {botany} from './botany.mjs';
import {visitors} from './visitors.mjs';
const root=dirname(fileURLToPath(import.meta.url));
export function drawSeparations(params, detail=true) {
  const type=params.type;
  const letteringGroup=type.title.map((word,i)=>lettering(word,...type.titleBoxes[i])).join('');
  const typography=group('typography',label(type.subtitle,53,71,19,2.6)+letteringGroup+stroke('M54 486 H242',1.15)+label(type.date,54,527,23,1.6));
  const moon=group('waxing-moon',path('M689 65 C674 61 660 71 657 85 C654 103 671 119 688 113 Q698 110 703 100 C689 110 672 103 670 89 Q668 73 689 65Z'));
  const inner=[botany(params,detail),typography+moon+visitors(params,detail)];
  return inner.map((layer,i)=>`<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 1280 720">
<title>${['Night Garden — vermilion flower stencil','Night Garden — indigo visitors and type stencil'][i]}</title>
<defs>${screen('fine-screen',2.7,0.79,27)}${screen('open-screen',3.05,1.14,-16)}</defs>
<rect width="1280" height="720" fill="white"/>
${layer}
</svg>\n`);
}

if (process.argv[1] && realpathSync(process.argv[1])===fileURLToPath(import.meta.url)) {
  const params=JSON.parse(readFileSync(join(root,'parameters.json'),'utf8'));
  const plates=drawSeparations(params,!process.argv.includes('--construction'));
  for (const [i,name] of ['garden.svg','visitors.svg'].entries()) {
    writeFileSync(join(root,name),plates[i]);
  }
}
