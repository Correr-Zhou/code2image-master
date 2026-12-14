"""World-space dune sections, camera, animal support, and growth colonies (metres)."""
from dataclasses import dataclass
import math
import numpy as np

def sigmoid(x):
    return (np.tanh(x * .5) + 1.) * .5

def ridge(x):
    return 14.5 - .31*x + 1.7*np.sin(.27*x-.4) + .32*np.sin(.78*x)

def height(x,z):
    # A steeper slip face on the inland side, and the long, softer windward slope.
    x,z=np.asarray(x),np.asarray(z)
    offset=z-ridge(x)
    width=np.where(offset<0, 4.9+.65*np.sin(.5+x*.22), 3.6)
    shoulder=(.73+2.02*sigmoid((x-.8)*.68)+.2*np.sin(.76*x)+.11*np.cos(1.25*x))
    main=shoulder*np.exp(-(offset/width)**2)
    middle=(.79+.43*np.sin(.23*x+1.2)+.28*np.cos(.39*x))*np.exp(-((z-25.5-2.2*np.sin(x*.11))/4.7)**2)
    far=(.8+1.05*np.sin(.11*x+.4)**2)*np.exp(-((z-46.-3*np.cos(x*.11))/5)**2)
    lip=(.14+.52*sigmoid(-(x+1)*2)+.09*np.sin(x*2.1))*np.exp(-((z-5-.38*x)/2.5)**2)
    return .16 + main+middle+far+lip+.11*np.cos(x*.56+z*.61)*np.exp(-((z-9)/10.)**2)

def normal(x,z):
    step=.025
    a=-(height(x+step,z)-height(x-step,z))/(2*step)
    c=-(height(x,z+step)-height(x,z-step))/(2*step)
    d=np.sqrt(1+a*a+c*c)
    return a/d,1/d,c/d

@dataclass
class Camera:
    x:float
    z:float
    eye:float
    yaw:float
    focal:float
    horizon:float
    def __post_init__(self):
        self.sn=math.sin(math.radians(self.yaw))
        self.cs=math.cos(math.radians(self.yaw))
    def project(self,x,y,z):
        dx,dz=x-self.x,z-self.z
        depth=dx*self.sn+dz*self.cs
        return (.5+self.focal*(dx*self.cs-dz*self.sn)/depth,
                self.horizon-self.focal*(16/9)*(y-self.eye)/depth)
    def section(self,u,depth):
        tx=(u-.5)*depth/self.focal
        return self.x+depth*self.sn+tx*self.cs,self.z+depth*self.cs-tx*self.sn

VIEWS=[
 Camera(.3,-1.7,2.3,0,.88,.36), Camera(2,-1.2,1.85,-6,.93,.41),
 Camera(-2.2,-.6,2.3,10,.91,.385),Camera(.1,-2.7,1.64,0,1.03,.405),
 Camera(2.7,-2.4,2.95,-8,1.03,.34),Camera(-2.65,-2.1,1.74,13,1.08,.435)]
FOX=(-1.63,8.35)
# Colony center, width/depth of footprint, height, number of parent tussocks.
COLONIES=[(-3.1,7.75,1.0,.92,.37,29),(-2.17,8.48,.41,.38,.19,14),
 (-3.95,10.2,1.8,.63,.25,29),(-5.8,13,2.5,.85,.23,37),
 (-1.65,4.35,1.05,.68,.47,35),(-3.25,3.3,1.2,.9,.54,25),
 (-.33,3.46,.4,.31,.20,6),(1.70,4.35,.38,.37,.28,9),(3.85,5.74,.83,.8,.35,23),
 (5.40,10.7,.67,.51,.18,9),(4.63,15.25,1.25,.48,.16,19), (7.5,14.5,1.1,.45,.23,16),
 (-.88,12.78,.68,.32,.10,8),(-9.0,20.6,3,.9,.18,24)]
