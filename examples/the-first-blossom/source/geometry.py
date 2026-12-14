"""Native clay surfaces in a 1000-unit-wide composition plane."""
import math
import numpy as np
from scipy.interpolate import PchipInterpolator, CubicHermiteSpline

def camera(c):
    yaw,tip,roll,scale,cu,cv=np.array(c,float)
    y,p,r=np.radians([yaw,tip,roll])
    ux=np.array([math.cos(y),0,-math.sin(y)])
    uy=np.array([math.sin(p)*math.sin(y),math.cos(p),math.sin(p)*math.cos(y)])
    basis=np.array([math.cos(r)*ux-math.sin(r)*uy,math.sin(r)*ux+math.cos(r)*uy])
    return basis*scale,np.array([cu,cv]),np.cross(basis[0],basis[1])
def curve(points):
    a=np.array(points,float);dist=np.r_[0,np.cumsum(np.hypot(*np.diff(a[:,:2],axis=0).T))]
    t=np.linspace(0,dist[-1],math.ceil(dist[-1]*2.9))
    tang=np.gradient(a[:,:2],dist,axis=0)
    xy=CubicHermiteSpline(dist,a[:,:2],tang)(t)
    rad=PchipInterpolator(dist,a[:,2])(t)
    return xy,rad,t
def cells(x,y,scale):
    return (x/scale-140),(y/scale-110)
class Relief:
    def __init__(self,scale):
        self.s=scale
        self.h=np.zeros((int(790*scale),int(1280*scale)),np.float32)
        self.petal=np.zeros_like(self.h)
        self.wood=np.zeros_like(self.h)
        self.bud=np.zeros_like(self.h)
    def patch(self,cx,cy,wx,wy):
        s=self.s
        x0=max(0,int((cx-wx+140)*s));x1=min(self.h.shape[1],int((cx+wx+140)*s)+2)
        y0=max(0,int((cy-wy+110)*s));y1=min(self.h.shape[0],int((cy+wy+110)*s)+2)
        y,x=np.ogrid[y0:y1,x0:x1]
        X,Y=cells(x.astype(np.float32),y.astype(np.float32),s)
        return np.s_[y0:y1,x0:x1],X-cx,Y-cy
    def add(self,sl,top,material=None):
        h=self.h[sl]
        if material is not None:
            q=material[sl]
            np.maximum(q,np.clip(top*1.3,0,1),out=q)
        np.maximum(h,top,out=h)
    def bough(self,pts,i,detail=False):
        xy,r,t=curve(pts);tangent=np.gradient(xy,axis=0);tangent/=np.hypot(*tangent.T)[:,None]
        # Signed cross-branch coordinate and distance along the wood are retained for carving.
        lo=xy.min(axis=0)-r.max()-3; hi=xy.max(axis=0)+r.max()+3
        c=(lo+hi)/2;sl,X,Y=self.patch(*c,*((hi-lo)/2))
        cx=X+c[0];cy=Y+c[1]
        h=self.h[sl];zz=np.zeros_like(h);across=np.zeros_like(h);along=np.zeros_like(h)
        width=np.zeros_like(h);xx0=sl[1].start;yy0=sl[0].start
        for (x,y),rad,t0,(tx,ty) in zip(xy,r,t,tangent):
            inner,dx,dy=self.patch(x,y,rad+1,rad+1)
            sy=slice(inner[0].start-yy0,inner[0].stop-yy0);sx=slice(inner[1].start-xx0,inner[1].stop-xx0)
            local=zz[sy,sx]; dr=dx*dx+dy*dy
            tall=.4+rad*(.72 if i==0 else .80)
            z=tall*np.sqrt(np.maximum(0,1-dr/(rad*rad)))
            keep=z>local
            along[sy,sx][keep]=t0; across[sy,sx][keep]=np.broadcast_to((-ty*dx+tx*dy)/rad,z.shape)[keep];width[sy,sx][keep]=rad
            np.maximum(local,z,out=local)
        v=across;t=along
        if detail:
            # Fissures follow displaced growth bands, sometimes subsiding below the glaze.
            edge=np.clip(zz/(width+.1),0,1)
            drift=v+.16*np.sin(.015*t+i+.9*v)+.12*np.sin(.049*t+v*2.2)+.045*np.sin(.102*t-.8*v)
            seam=np.zeros_like(zz);shoulder=np.zeros_like(zz)
            for j,loc in enumerate([-.86,-.66,-.46,-.25,-.06,.18,.39,.64,.85]):
                wandering=loc+.075*np.sin(t*(.019+.005*(j%3))+j*2.41)+.028*np.sin(.101*t+j*1.31)
                d=drift-wandering
                envelope=np.clip(.32+.60*np.sin(t*(.037+j*.001)+j*2.71)+.25*np.sin(t*.091+j),0,1)
                seam+=np.exp(-(d/(.025+.016*(j%3)))**2)*envelope
                shoulder+=np.exp(-((d+.071)/.080)**2)*envelope
            coarse=np.sin(3.8*v+.024*t+1.17*i)+.55*np.sin(6*v-.017*t+i)
            zz+=edge*(width*(.036*coarse-.104*seam+.050*shoulder))
            if i==0:
                # The long crest dies into a broad compressed face between nodes.
                # A scalloped transition lets a short fissure resume at the collar.
                Xw=cx+np.zeros_like(zz); mid=np.exp(-((Xw-354.)/50.)**2)+.79*np.exp(-((Xw-244.)/44.)**2)
                face=mid*np.exp(-((v+.34+.11*np.sin(t*.028))/.47)**4)
                zz-=edge*face*width*.094
                zz+=edge*face*width*(.073*seam-.036*shoulder)
                interruption=np.exp(-((Xw-385.)/19.)**2)*np.exp(-((v+.08)/.29)**2)
                zz+=width*.026*edge*interruption*np.sin(.23*t+v*5.4)
            if i==0:
                # Bark plates swell beside a dormant node and recede along the run.
                plates=np.sin(t*.24+v*6+.9*np.sin(t*.13+v*5))
                zz+=.025*width*edge*plates*np.clip((np.sin(t*.061+v*4)-.17),0,1)
        elif i==0:
            edge=np.clip(zz/(width+.1),0,1)
            phase=4.4*v+.32*np.sin(.039*t+i)+.37*np.sin(.017*t+v*3)+.21*np.sin(.082*t+v)
            zz+=edge*(.035*width+.2)*(np.sin(phase*5.6)+.44*np.sin(phase*10.2+t*.011))
        self.add(sl,zz,self.wood)
    def knot(self,x,y,r,angle):
        sl,X,Y=self.patch(x,y,r*1.6,r*1.6)
        a=np.radians(angle);u=(X*np.cos(a)+Y*np.sin(a))/(r*1.02);v=(-X*np.sin(a)+Y*np.cos(a))/(r*.64)
        th=np.arctan2(v,u)
        q=np.hypot(u+.13*np.sin(2.7*v)-.08,v+.11*u*u)
        ring=np.exp(-((q-.69-.09*np.sin(2*th+.6)-.04*np.sin(3*th))/.17)**2)
        inner=np.exp(-((q-.36-.10*np.sin(th+1))/.10)**2)
        depression=np.exp(-(((u+.08)/.29)**2+((v+.02)/.21)**2))
        self.h[sl]+=r*(.19*ring+.083*inner-.255*depression)*np.clip(1.65-q,0,1)

    def stem(self,points,heights,radii,material):
        """Swept segments whose end heights meet the receiver on both sides."""
        for i in range(len(points)-1):
            p=np.array(points[i]);q=np.array(points[i+1]);d=q-p
            r=max(radii[i:i+2]);c=(p+q)/2
            sl,X,Y=self.patch(*c,abs(d[0])/2+r+1,abs(d[1])/2+r+1)
            t=np.clip(((X+d[0]/2)*d[0]+(Y+d[1]/2)*d[1])/(d@d+1e-7),0,1)
            dd=np.hypot(X+d[0]/2-d[0]*t,Y+d[1]/2-d[1]*t)
            rad=radii[i]*(1-t)+radii[i+1]*t
            raised=(heights[i]*(1-t)+heights[i+1]*t)*np.sqrt(np.clip(1-(dd/rad)**2,0,1))
            self.add(sl,raised,material)

    def budshape(self,anchor,radius,angle,branch_radius):
        a=np.radians(angle);direction=np.array([np.sin(a),-np.cos(a)])
        side=np.array([np.cos(a),np.sin(a)])
        # A scaly closed ball sits in its cup on a short, visible pedicel.
        start=np.array(anchor);neck=start+direction*(branch_radius+.13*radius)
        center=neck+direction*radius*.58
        self.stem([start,neck,center],[2.7,2.9,3.6],[2.8,1.8,2.],self.wood)
        r=radius;x,y=center
        sl,X,Y=self.patch(x,y,r*1.6,r*1.6)
        v=(X*direction[0]+Y*direction[1])/r
        u=(X*side[0]+Y*side[1])/r
        b=1-((v-.12)/.90)**2-(u/(.71-.10*v))**2
        mask=np.clip(6*b,0,1)
        bowl=(.19*r+.57*r*np.sqrt(np.maximum(b,0)))*mask
        furrow=.065*r*np.exp(-((u-.22*v-.10*np.sin(2*v))/.092)**2)*np.clip(b*2,0,1)
        scar=.092*r*np.exp(-((v+.24+.22*np.cos(u*4.7))/.14)**2)
        self.add(sl,bowl-furrow+scar*mask,self.bud)

    def flower(self,x,y,r,detail=True):
        # Five separately modelled obovate petals with different lips and roll.
        # Near petals cover far petals through their painted footprints.
        sl,X,Y=self.patch(x,y,r*1.4,r*1.4)
        patch=self.h[sl]; petal=self.petal[sl]
        local=np.zeros_like(patch)
        profiles=[(-154,1.10,.52,-.12,5.1,.11),(-83,.98,.57,.17,5.8,-.09),
                  (-13,1.02,.50,-.21,7.4,.02),(62,.85,.56,.27,8.6,-.16),
                  (131,1.01,.54,-.19,9.8,.12)]
        for k,(deg,length,wide,roll,base,skew) in enumerate(profiles):
            a=np.radians(deg);u=(X*np.cos(a)+Y*np.sin(a))/(r*length)
            v=(-X*np.sin(a)+Y*np.cos(a))/r
            v=v-skew*u*(.2+.8*u)-.045*np.sin(u*4+k)*u
            notch=.071*np.exp(-((v-.055*np.sin(k))/.14)**2)*np.clip((u-.52)*3,0,1)
            scallop=.024*np.sin(12*v+1.6*k)*np.clip((u-.65)*4,0,1)
            q=((u-.50+notch+scallop)/.53)**2+(v/(wide*(.48+.66*np.clip(u,0,1))))**2
            d=1-q;mask=np.clip(d*13,0,1);uu=np.clip(u,0,1)
            side=v/(wide*(.48+.66*np.clip(u,0,1)))
            lip=(2.2+2.0*np.sin(k+2.3*side)**2)*np.exp(-((d-.12)/.17)**2)
            surface=base-1.7*uu+8.1*uu**2+(4.0+4*roll)*side**2+5*roll*side+lip
            # Fanned shallow veins disappear into the broad petal cheek.
            fan=v/(.24+uu)
            for j,axis in enumerate([-.46,-.24,0,.20,.41]):
                trace=axis+.04*np.sin(5*uu+k+j)
                surface-=.82*np.exp(-((fan-trace)/.022)**2)*np.clip((uu-.12)*4,0,1)*np.clip((1.06-uu)*6,0,1)
            surface+=.70*np.sin(uu*6-3*side+k)*uu
            # Occlusion allows the near lip to cross the back petal cleanly.
            local[:]=local*(1-mask)+surface*mask
            np.maximum(petal,mask,out=petal)
        np.maximum(patch,local,out=patch)
        q=np.hypot(X*.93,Y*1.02)/r
        disk=(8.5+2*np.cos(q*18))*np.clip((.20-q)*30,0,1)
        self.add(sl,disk,self.petal)
        for k in range(28):
            a=k*2.399+.2;frac=((k*11)%28)/27
            reach=r*(.15+.19*frac)
            ox=x+np.cos(a)*r*.035;oy=y+np.sin(a)*r*.038
            tx=x+np.cos(a)*reach;ty=y+np.sin(a)*reach*.83
            mx=(ox+tx)/2+1.7*np.cos(a-1.55);my=(oy+ty)/2+1.7*np.sin(a-1.55)
            h0=10.5;ht=11.8+2.6*frac
            self.stem([(ox,oy),(mx,my),(tx,ty)],[h0,ht-1,ht],[.85,.64,.61],self.petal)
            part,U,V=self.patch(tx,ty,2.6,2.6)
            L=U*np.cos(a)+V*np.sin(a);N=-U*np.sin(a)+V*np.cos(a)
            q2=(L/1.6)**2+(N/.99)**2
            top=(ht+1.9*np.sqrt(np.maximum(0,1-q2)))*np.clip((1-q2)*7,0,1)
            self.add(part,top,self.petal)
