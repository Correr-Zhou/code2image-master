"""Generate the editable native painting, then render it at the publication dimensions."""
from pathlib import Path
import json, random, sys, subprocess
from drawing import Sheet
from geometry import Court
from ornament import frame,patterns
from court import sky,rear_wall,garden,paving,basin
from palace import gallery
from figures import person
from falcon import bird
from objects import service,perch

def pigment(g,seed):
    # Variable ink and opaque pigments are drawn on each form. Two surface scales give
    # the gold ground, tiles and cotton paper a shared, slightly uneven tooth.
    for name,frequency,octaves,amplitude,bias in [('paper-tooth','.79',3,.145,-.042),('pigment-bloom','.040',3,.068,-.015)]:
        g.definitions.append(f'<filter id="{name}" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="{frequency}" numOctaves="{octaves}" seed="{seed%97}" stitchTiles="stitch"/><feColorMatrix type="matrix" values="0 0 0 0 .20  0 0 0 0 .13  0 0 0 0 .06  {amplitude} 0 0 0 {bias}"/></filter>')
        g.raw(f'<rect x="0" y="0" width="1280" height="720" filter="url(#{name})"/>')

def manuscript(cfg):
    g=Sheet();c=Court(cfg);r=random.Random(cfg['seed'])
    patterns(g)
    g.rect(0,0,1280,720,'#ebdec0')
    with g.group(name='painted-field'):
        sky(g,c,cfg,r)
        paving(g,c,cfg,r)
        rear_wall(g,c)
        garden(g,c,cfg,r)
        gallery(g,c,cfg)
        basin(g,c,cfg,r)
        service(g,c)
        x,y=c.p(162,307,0);perch(g,x,y,.93*c.zoom)
        x,y=c.p(*c.anchors['keeper']);person(g,x,y,1.10*c.zoom,cfg['palette'])
        x,y=c.p(*c.anchors['bird']);bird(g,x,y,cfg['falcon_scale']*c.zoom)
    g.path("M0 0H1280V720H0Z M37 37V683H1243V37Z", "#ebdec0", "none")
    frame(g)
    pigment(g,cfg['seed'])
    return g

if __name__=='__main__':
    here=Path(__file__).resolve().parent
    cfg=json.loads((here/'parameters.json').read_text())
    target=Path(sys.argv[1]) if len(sys.argv)>1 else Path('final.png')
    svg=Path(sys.argv[2]) if len(sys.argv)>2 else target.with_suffix('.svg')
    manuscript(cfg).save(svg)
    subprocess.run(['node',str(here/'raster.cjs'),str(svg),str(target),str(cfg['canvas'][0])],check=True)
