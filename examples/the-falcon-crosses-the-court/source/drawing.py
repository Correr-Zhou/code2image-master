"""Small SVG drawing vocabulary used by the painting. Coordinates are manuscript page units."""
from contextlib import contextmanager
from math import cos, sin, pi
from html import escape

INK = '#403838'
class Sheet:
    def __init__(self):
        self.paint, self.definitions = [], []
        self.counter = 0

    def raw(self, markup):
        self.paint.append(markup)

    def path(self, d, fill='none', stroke=INK, width=0.8, extra=''):
        self.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {extra}/>')

    def poly(self, pts, fill, stroke=INK, width=0.8):
        self.path('M'+' '.join(f'{x:.3f},{y:.3f}' for x,y in pts)+'Z', fill,stroke,width)

    def rect(self, x,y,w,h,fill,stroke='none',sw=1):
        self.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def oval(self,x,y,rx,ry,fill,stroke='none',sw=0.7):
        self.raw(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    @contextmanager
    def group(self, transform='', name='', attrs=''):
        self.raw('<g '+(f'id="{name}" ' if name else '')+(f'transform="{transform}" ' if transform else '')+attrs+'>')
        yield
        self.raw('</g>')

    @contextmanager
    def clip(self,d):
        self.counter+=1; key=f'shape-{self.counter}'
        self.definitions.append(f'<clipPath id="{key}"><path d="{d}"/></clipPath>')
        with self.group(attrs=f'clip-path="url(#{key})"'): yield

    @contextmanager
    def pattern(self,name,w,h,transform=''):
        saved=self.paint;self.paint=[]
        yield
        t=f' patternTransform="{transform}"' if transform else ''
        self.definitions.append(f'<pattern id="{name}" patternUnits="userSpaceOnUse" width="{w}" height="{h}"{t}>'+''.join(self.paint)+'</pattern>')
        self.paint=saved

    def save(self,file):
        file.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 1280 720" stroke-linecap="round" stroke-linejoin="round"><title>The Falcon Crosses the Court</title><defs>'+''.join(self.definitions)+'</defs>'+''.join(self.paint)+'</svg>')

def closed(pts):return 'M'+' '.join(f'{x:.3f},{y:.3f}' for x,y in pts)+'Z'
def star(x,y,ro,ri,n=8,angle=-pi/2):
    return [(x+(ro if j%2==0 else ri)*cos(angle+pi*j/n),y+(ro if j%2==0 else ri)*sin(angle+pi*j/n)) for j in range(2*n)]
def arch(x,y,w,h):
    return f'M{x} {y+h}V{y+.43*h} Q{x} {y+.215*h} {x+w*.224} {y+.147*h} Q{x+w*.407} {y+.074*h} {x+w*.5} {y} Q{x+w*.6} {y+.071*h} {x+w*.776} {y+.147*h} Q{x+w} {y+.215*h} {x+w} {y+.43*h}V{y+h}Z'
