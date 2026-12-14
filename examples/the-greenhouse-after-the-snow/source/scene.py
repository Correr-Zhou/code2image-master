"""Editable greenhouse in metres. Camera looks along +y, z is up."""
import numpy as np
from math import atan, cos, sin, radians

BAYS=[-1.4,.55,2.5,4.45,6.4,8.35]
HALF=3.30
EAVE=2.4
RIDGE=4.25
OPEN_BAY=2
SUN=np.array([1.14,-.7,-1.])
CAMS={
 'threshold': ((-.64,-2.85,1.70),(.16,4.3,1.94),660),
 'low': ((-.84,-1.25,1.04),(.05,3.30,1.67),576),
 'lateral': ((-2.33,-1.10,1.54),(.66,3.50,1.99),568),
 'upper': ((-1.76,-1.78,2.32),(.63,3.70,1.67),568),
 'center': ((.58,-1.9,1.48),(-.05,3.3,1.95),602),
 'close': ((-1.47,-.22,1.28),(.77,3.8,1.94),480)
}
def roof(x): return RIDGE-(RIDGE-EAVE)*abs(x)/HALF
def opening():
    a,b=BAYS[OPEN_BAY:OPEN_BAY+2]
    return np.array([(x,y,roof(x)) for x,y in [(-HALF,a),(0,a),(0,b),(-HALF,b)]])
def receiver(z):
    o=opening()
    return o+((z-o[:,2])/SUN[2])[:,None]*SUN
def unit(a): return a/np.linalg.norm(a)
class Camera:
    def __init__(self,key):
        p,t,self.f=CAMS[key]
        self.pos=np.array(p); self.look=unit(np.array(t)-self.pos)
        self.right=unit(np.cross(self.look,[0,0,1])); self.up=unit(np.cross(self.right,self.look))
    def project(self,pts):
        d=np.atleast_2d(pts)-self.pos
        v=np.maximum(.04,d@self.look)
        return np.column_stack([500+self.f*(d@self.right)/v,281.25-self.f*(d@self.up)/v])

def aperture(revised=False):
    if not revised:return opening()
    a,b=BAYS[OPEN_BAY:OPEN_BAY+2]
    return np.array([(x,y,roof(x)) for x,y in [(-2.5,a),(-.65,a),(-.65,b),(-2.5,b)]])
def light_receiver(z,revised=False):
    o=aperture(revised)
    return o+((z-o[:,2])/SUN[2])[:,None]*SUN
