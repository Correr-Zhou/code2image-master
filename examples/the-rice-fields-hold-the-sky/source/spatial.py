"""Camera, stepped terrain, and reflection geometry for the rice terraces.
World axes are east (x), up (y) and forward (z); dimensions in metres.
"""
import numpy as np
from math import sin, cos, radians

def smooth(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)

def terrain(x,z):
    # Folded spurs converge on a shallow saddle. Isolines supply the dikes.
    return (1.40 + .021*z + .012*x +
            4.8*np.exp(-((x+17+.15*z)/23)**2-((z-13)/19)**2) +
            3.35*np.exp(-((x-28+.09*z)/18)**2-((z-43)/23)**2) +
            1.24*np.exp(-((x-5)/15)**2-((z+13)/9)**2) +
            .27*np.sin(.118*x+.049*z)+.16*np.sin(.192*z-.059*x))

class Camera:
    def __init__(self, spec, width, height):
        self.w,self.h=width,height
        x,y,z,yaw,down,fov=spec
        self.eye=np.array([x,y,z],dtype=np.float32)
        a,b=radians(yaw),radians(down)
        self.forward=np.array([sin(a)*cos(b),-sin(b),cos(a)*cos(b)])
        self.right=np.array([cos(a),0,-sin(a)])
        self.up=np.cross(self.forward,self.right)
        self.f=width/(2*np.tan(radians(fov)/2))
    def project(self,pts):
        vec=np.asarray(pts)-self.eye
        d=vec@self.forward
        return np.stack([self.w/2+self.f*(vec@self.right)/d,
                         self.h/2-self.f*(vec@self.up)/d],axis=-1)
    def rays(self):
        x=(np.arange(self.w,dtype='f')+.5-self.w/2)/self.f
        y=(self.h/2-.5-np.arange(self.h,dtype='f'))/self.f
        return tuple(np.float32(self.forward[i]+x[None,:]*self.right[i]+y[:,None]*self.up[i]) for i in range(3))

def basin(x,z):
    # Two cultivated slopes bow around a longer, level basin at their meeting.
    left=-3.3+3.0*np.exp(-((z-15)/9.0)**2)-.13*(z-15)
    right=13.0+.25*(z-15)+2.8*np.sin(z*.12)
    blend=(smooth((x-left+5)/6)*smooth((right+5-x)/6)*
           smooth((z+1.5)/8)*smooth((48-z)/13))
    return terrain(x,z)*(1-blend)+(3.84+.08*np.sin(.135*z+.08*x))*blend
