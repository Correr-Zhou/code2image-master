"""Small native SVG palette: opaque shapes, broken strokes and clipped directional paint."""
import math,random,json
from pathlib import Path
params=json.loads((Path(__file__).parent/'parameters.json').read_text())
class Panel:
    def __init__(self,detail=True):
        self.data=[];self.defs=[];self.r=random.Random(params['pigment_seed']);self.detail=detail;self.count=0
    def path(self,d,color,stroke='none',w=1,o=1):
        self.data.append(f'<path d="{d}" fill="{color}" stroke="{stroke}" stroke-width="{w}" opacity="{o}" stroke-linecap="round" stroke-linejoin="round"/>')
    def line(self,d,color,w=1,o=1):self.path(d,'none',color,w,o)
    def oval(self,x,y,rx,ry,c,o=1):
        self.data.append(f'<ellipse cx="{x:.3f}" cy="{y:.3f}" rx="{rx:.3f}" ry="{ry:.3f}" fill="{c}" opacity="{o}"/>')
    def group(self,name='',t=''):
        identity=f' id="{name}"' if name else ''
        self.data.append(f'<g{identity} transform="{t}">')
    def end(self):self.data.append('</g>')
    def clip(self,d):
        self.count+=1;k=f'clip{self.count}';self.defs.append(f'<clipPath id="{k}"><path d="{d}"/></clipPath>');self.data.append(f'<g clip-path="url(#{k})">')
    def grad(self,name,colors,vec=(0,0,1,1)):
        x,y,u,v=vec
        self.defs.append(f'<linearGradient id="{name}" x1="{x}" y1="{y}" x2="{u}" y2="{v}">'+''.join(f'<stop offset="{p}" stop-color="{c}"/>' for p,c in colors)+'</linearGradient>')
        return f'url(#{name})'
    def hatch(self,d,box,count,angle,span,colors,w=(.35,1.2),alpha=.4,bow=.06):
        if not self.detail:return
        self.clip(d);r=self.r;x0,y0,x1,y1=box
        # Reuse one painted path per pigment and weight to keep the SVG compact.
        batches=[[] for i in range(len(colors)*4)]
        for i in range(count):
            x=r.uniform(x0,x1);y=r.uniform(y0,y1);a=angle(x,y) if callable(angle) else angle
            a=math.radians(a+r.gauss(0,4));le=r.uniform(*span);u=math.cos(a)*le;v=math.sin(a)*le
            j=r.randrange(len(batches));b=r.uniform(-bow,bow)
            batches[j].append(f'M{x:.2f},{y:.2f}q{u*.54-v*b:.2f},{v*.54+u*b:.2f} {u:.2f},{v:.2f}')
        for j,els in enumerate(batches):self.line(''.join(els),colors[j//4],round(w[0]+(w[1]-w[0])*(j%4)/3,3),round(alpha*params['hatch_strength'],3))
        self.end()
    def poly(self,pts,c):self.path('M'+' L'.join('%.3f %.3f'%tuple(p) for p in pts)+'Z',c)
    def save(self,path):
        Path(path).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{params['width']}" height="{params['height']}" viewBox="0 0 1200 675"><title>{params['title']}</title><desc>A secular workshop panel. An apprentice draws waxed thread through a leather falconry hood while a peregrine watches from a block perch.</desc><defs>'+''.join(self.defs)+'</defs>'+''.join(self.data)+'</svg>')
