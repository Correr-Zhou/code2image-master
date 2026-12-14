"""The original, sun-bleached red lane line. The bobbins turn around the drawn cable."""
import math
from random import Random
import numpy as np
from geometry import V,unit,ropepath
from paint import blend,tint
def lane_divider(c,ws,base):
    raw=np.array(ropepath(ws));ds=np.r_[0,np.cumsum(np.linalg.norm(np.diff(raw,axis=0),axis=1))]
    def at(t):return np.array([np.interp(t,ds,raw[:,k]) for k in range(3)])
    c.path(raw,'#75564c',1.25)
    rng=Random(887)
    light=unit(V(.5,-.48,1));angles=np.linspace(0,2*math.pi,13)
    for i,t in enumerate(np.arange(.064,ds[-1]-.050,.142)):
        centre=at(t);axis=unit(at(t+.043)-at(t-.043))
        v=unit(np.cross(EZ,axis));w=unit(np.cross(axis,v));normals=[math.cos(a)*v+math.sin(a)*w for a in angles]
        shade=blend(base,rng.choice(['#d58860','#ba6249','#a04942','#d85636']),rng.uniform(.1,.4))
        def ring(along,radius):
            return [centre+axis*along+radius*n for n in normals]
        # Hollow shaft with three closely fitted annular ribs. Near rim covers the far shell.
        rings=[(-.062,.025),(-.056,.043),(-.049,.054),(-.039,.054),(-.035,.046),(-.017,.046),(-.014,.055),(-.003,.055),(.002,.047),(.030,.047),(.034,.055),(.046,.055),(.051,.044),(.056,.028)]
        polys=[]
        for k in range(len(rings)-1):
            a,ra=rings[k];b,rb=rings[k+1];A=ring(a,ra);B=ring(b,rb)
            for j in range(12):
                n=unit((normals[j]+normals[j+1])*.50-axis*(rb-ra)/(b-a))
                poly=[A[j],A[j+1],B[j+1],B[j]]
                ctr=np.mean(poly,axis=0)
                if n@(c.cam.eye-ctr)<0:continue
                lambert=n@light
                col=blend(shade,'#e89b6b',.39*max(0,lambert)**1.9)
                if lambert<.16:col=blend(col,'#6b393a',.35*(.20-lambert))
                if k in [2,6,10]:col=tint(col,4.6)
                polys.append(((ctr-c.cam.eye)@c.cam.fw,poly,col))
        for along,sg in [(-.062,-1),(.056,1)]:
            end=centre+axis*along
            if sg*axis@(c.cam.eye-end)>0:
                polys.append(((end-c.cam.eye)@c.cam.fw,ring(along,.026),blend(shade,'#86524d',.38)))
        for _,ps,col in sorted(polys,key=lambda it:-it[0]):c.face(ps,col)
EZ=V(0,0,1)
