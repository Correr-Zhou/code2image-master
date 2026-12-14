"""The selected oblique camera, surface coordinates and two-link figure construction."""
from math import hypot,sqrt
class Court:
    def __init__(self,params):
        self.shear,self.rise,self.base,self.zoom=params['camera']
        self.anchors=params['anchors']
    def p(self,x,y,z=0):
        return 640+(x+self.shear*(y-170)-640)*self.zoom, 360+(self.base+self.rise*y-z-360)*self.zoom
    def plane(self,x,y,z,kind):
        X,Y=self.p(x,y,z); s=self.zoom
        # Unit vectors of each plane, local coordinates on walls increase downwards.
        if kind=='floor':return f'matrix({s} 0 {self.shear*s} {self.rise*s} {X} {Y})'
        if kind=='return':return f'matrix({self.shear*s} {self.rise*s} 0 {s} {X} {Y})'
        return f'matrix({s} 0 0 {s} {X} {Y})'
def octagon(box,t=0,cut=53):
    x,y,X,Y=box;x+=t;y+=t;X-=t;Y-=t;d=cut-t*.4
    return [(x+d,y),(X-d,y),(X,y+d),(X,Y-d),(X-d,Y),(x+d,Y),(x,Y-d),(x,y+d)]
def solve(root,target,l1,l2,bend):
    x,y=root;dx,dy=target[0]-x,target[1]-y;d=hypot(dx,dy)
    k=(d*d+l1*l1-l2*l2)/(2*d); h=sqrt(max(0,l1*l1-k*k))*bend
    return [root,(x+(dx*k-dy*h)/d,y+(dy*k+dx*h)/d),target]
def pose(witness=False):
    return {'open_arm':solve((-4,-125),(37,-137) if witness else (56,-151),36,33,1),
            'folded_arm':solve((5,-124),(-16,-103) if witness else (-14,-80),35,30,1),
            'back_leg':solve((-2,-76),(-20,-4),39,38,-1),
            'near_leg':solve((7,-76),(33,-3),40,40,-1)}
