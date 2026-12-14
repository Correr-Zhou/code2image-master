"""Selected bank and the chipped crowned tablet; all attachments share these anchors."""
import numpy as np
from geometry import Scene,Camera,arr

class PlateScene(Scene):
    origin=arr([600,383,0])
    span={-1:arr([-153,-248,-118]),1:arr([-147,212,145])}
    chord=arr([-186,87,-4])
    body=arr([.87,-.49,.02]);cross=arr([.49,.87,.15])
    camber_axis=arr([0,0,1])
    stone_end=654

    def bank(self,camera,turn,roll):
        """Pivot the entire insect in 3-D at the apex brushing the bent capsule."""
        tip=self.tip.copy()
        view_axis=np.cross(camera.r,camera.d)

        def rotate(v,axis,angle):
            a=np.radians(angle)
            return v*np.cos(a)+np.cross(axis,v)*np.sin(a)+axis*np.dot(axis,v)*(1-np.cos(a))

        def pose(v):
            return rotate(rotate(v,arr([0,1,0]),turn),view_axis,roll)

        self.origin=tip+pose(self.origin-tip)
        self.span={side:pose(v) for side,v in self.span.items()}
        self.chord=pose(self.chord)
        self.body=pose(self.body)
        self.cross=pose(self.cross)
        self.camber_axis=pose(self.camber_axis)

    def crest(self,x):
        x=np.asarray(x)
        step=np.interp(x,[510,540,551,570,581,601,620,642,655],[0,3,7,16,26,39,40,47,58])
        wear=1.3*np.sin(x*.163)+.64*np.sin(x*.439)+.3*np.sin(x*1.126)
        return 614+.00024*(x-402)**2+step+2*np.sin(x/38)+wear
    def stems(self):
        t=self.tip;out=[]
        for dx,lean,h in [(-17,-4,11),(-12,-6,14),(-7,-3,8),(0,8,0),(6,3,16),(12,5,10),(18,6,13)]:
            x=t[0]+dx-8
            root=self.stone([x],0)[0];root[2]=t[2]-.9
            # Brushed head is to the outside of the wing and tilted across the tip.
            top=root+arr([lean,-h,0]) if h else t+arr([3.4,1.4,-.9])
            ts=np.linspace(0,1,40)[:,None]
            out.append(root+(top-root)*ts+arr([-5.3 if not h else -1.5,0,0])*np.sin(ts*np.pi))
        return out

def chosen_camera(scene,settings):
    return Camera(24,8,1.02,scene.tip,settings['wing_tip'])
