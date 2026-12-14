"""Shared stage, light from the fly space, and the heavy traveler curtains."""
import numpy as np
import cv2
from numba import njit
from space import vec, unit, front, cloth, Camera
from marks import noise_field,sample

CAMERA=Camera((-68,-512,87),(-15,25,52),1450)
GAP_X=-83

def fabric(t,h,bank,gap):
    a=cloth(t,h,bank,gap)
    # The bottom of each free selvage pulls a little past its carrier.
    a[...,0]-=45
    a[...,0]+=bank*np.exp(-t/14)*(3*np.sin(h/53)-4*np.exp(-h/24))
    return a

def xz(y):
    return lambda a: np.column_stack([a[:,0],np.full(len(a),y),a[:,1]])

def stage_planes(p):
    rng=p.rng;cam=p.cam
    # Intersect the viewing rays with boards and rear wall. Values are transferred only to their receiver.
    yy,xx=np.mgrid[:p.h,:p.w].astype('float32')
    cx, cy = cam.principal_point
    uv=(xx/p.S-cx)/cam.focal;vv=(cy-yy/p.S)/cam.focal
    d=cam.f+uv[:,:,None]*cam.r+vv[:,:,None]*cam.u
    eye=cam.eye
    wall=eye+d*((210-eye[1])/d[:,:,1])[:,:,None]
    wx,wh=wall[:,:,0],wall[:,:,2]
    back=72+10*np.sin(wx*.031)+.06*np.minimum(wh,85)+20*np.exp(-((wx+105)/20)**2)+18*np.exp(-((wh-12)/40)**2)
    p.im[:]=np.uint8(np.clip(back,0,230))
    # Back of a scenic flat: stretchers, rear braces, a working line disappearing into the flies.
    for x in [-126,-95,-53]:
        p.fill([(x,192,0),(x+2.3,192,0),(x+2.3,192,260),(x,192,260)],50)
        p.line([(x,192,0),(x,192,245)],90,.7)
    for z in [20,105]:
        p.fill([(-160,191,z),(-40,191,z+10),(-40,191,z+12.4),(-160,191,z+2.4)],57)
    for x in [-111,-109]:
        p.line([(x,158,3),(x+.3,158,93),(x-.2,158,260)],49,.7)
    ray_z=np.where(abs(d[:,:,2])<.00001,-.00001,d[:,:,2])
    v=(-eye[2]/ray_z)
    X=np.clip(eye[0]+d[:,:,0]*v,-2000,2000)
    Y=np.clip(eye[1]+d[:,:,1]*v,-2000,2000)
    floor=(v>0)&(Y>=front(X))&(Y<210)
    # Elliptical grazing pool from the front, overlaid with clipped spill through the drawn opening.
    spill_x=GAP_X+1.36*(80-Y);spread=.5*p.params['curtain_gap_cm']+.18*np.maximum(80-Y,0)
    spill=np.exp(-((X-spill_x)/spread)**4)*np.exp(-np.maximum(80-Y,0)/220)*(Y<83)
    light=77+117*np.exp(-((X-21)/149)**2-((Y-9)/113)**2)+41*spill*p.params['afterlight']
    light+=6*np.sin(.016*X+.2*np.sin(.27*Y))
    p.im[floor]=np.uint8(np.clip(light[floor],0,245))
    # Broken seams, knots and broad dry scuffs follow the wear direction of individual boards.
    for j in range(-2,13):
        y=17*j+5
        for k in range(24):
            x=rng.uniform(-270,252);end=x+rng.uniform(7,34)
            if y < front(x) or (33<x<92 and y<0):continue
            mid=np.array([x,y,0]);px=p.project([mid])[0].astype(int)
            if not (0<=px[0]<p.w and 0<=px[1]<p.h):continue
            c=int(p.im[px[1],px[0]])-rng.uniform(12,42)
            p.line([mid,(end,y+.22,0)],c,rng.uniform(.4,.9))
        for k in range(2):
            x=-195+j%3*65+k*193+rng.uniform(-20,20)
            p.line([(x,y+.1,0),(x+.4,y+16.7,0)],100,.55)
    for k in range(980):
        x=rng.uniform(-270,265);y=rng.uniform(-34,125)
        if y < front(x) or (43<x<86 and -27<y<-5):continue
        xy=p.project([(x,y,0)])[0].astype(int)
        if not (0<=xy[0]<p.w and 0<=xy[1]<p.h):continue
        val=int(p.im[xy[1],xy[0]])+rng.normal(-.8,14)
        length=rng.uniform(1.6,21)
        p.line([(x,y,0),(x+.6*length,y+.1,0),(x+length,y+rng.uniform(-.4,.4),0)],val,rng.uniform(.28,1.1))
    # Curved wooden nosing and paneled fascia. Planted figures interrupt the upper lip naturally.
    xs=np.linspace(-420,420,181)
    def band(za,zb,c,d=0):
        a=np.column_stack([xs,front(xs)-d,0*xs+za])
        b=a.copy();b[:,2]=zb
        p.fill(np.concatenate([a,b[::-1]]),c)
    band(-1,-180,28)
    band(0,-1.8,130,.22);band(-1.8,-3.2,77,.55);band(-3.1,-5,49,0)
    band(-5,-5.8,73);band(-7,-9,21)
    for x in np.arange(-360,390,95):
        sides=np.linspace(x+4,x+86,30)
        def rail(z):return [(v,front(v)-.1,z) for v in sides]
        p.line(rail(-13),45,.9)
        for x0 in [sides[0],sides[-1]]:
            p.line([(x0,front(x0),-14),(x0,front(x0),-53)],39,1.1)
        p.line(rail(-14),19,1.2)
    return floor

@njit(cache=False)
def uv_mesh(projected,depths,uv,buf,ub,vb):
    n,m,_=projected.shape
    H,W=buf.shape
    for i in range(n-1):
        for j in range(m-1):
            for tri in range(2):
                i0,j0=i,j
                i1,j1=(i+1,j) if tri==0 else (i+1,j+1)
                i2,j2=(i+1,j+1) if tri==0 else (i,j+1)
                x0,y0=projected[i0,j0]
                x1,y1=projected[i1,j1]
                x2,y2=projected[i2,j2]
                det=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
                if abs(det)<1e-7:continue
                for y in range(max(0,int(np.floor(min(y0,y1,y2)))),min(H,2+int(max(y0,y1,y2)))):
                    for x in range(max(0,int(np.floor(min(x0,x1,x2)))),min(W,2+int(max(x0,x1,x2)))):
                        a=((y1-y2)*(x+.5-x2)+(x2-x1)*(y+.5-y2))/det
                        b=((y2-y0)*(x+.5-x2)+(x0-x2)*(y+.5-y2))/det
                        c=1-a-b
                        if a<0 or b<0 or c<0:continue
                        z=a*depths[i0,j0]+b*depths[i1,j1]+c*depths[i2,j2]
                        if z<buf[y,x]:
                            buf[y,x]=z
                            ub[y,x]=a*uv[i0,j0,0]+b*uv[i1,j1,0]+c*uv[i2,j2,0]
                            vb[y,x]=a*uv[i0,j0,1]+b*uv[i1,j1,1]+c*uv[i2,j2,1]
def curtains(p,detailed=True):
    gap=p.params['curtain_gap_cm'];rng=p.rng
    dep=np.full(p.im.shape,1e5,dtype='float32')
    for bank in [-1,1]:
        ub=np.full(p.im.shape,-1,dtype='float32');vb=np.zeros_like(ub)
        t,h=np.meshgrid(np.arange(0,445,1.25),np.arange(0,326,4))
        uv=np.stack([t,h],-1);points=fabric(t,h,bank,gap)
        xy=p.project(points); depths=(points-p.cam.eye)@p.cam.f
        uv_mesh(xy,depths,uv,dep,ub,vb)
        m=ub>=0;t,h=ub[m],vb[m]
        pt=fabric(t,h,bank,gap)
        du=fabric(t+.13,h,bank,gap)-pt;dv=fabric(t,h+.15,bank,gap)-pt
        n=bank*np.cross(du,dv);n/=np.maximum(.0001,np.linalg.norm(n,axis=1)[:,None])
        incoming=np.array(p.params['working_light_xyz'])-pt
        incoming/=np.linalg.norm(incoming,axis=1)[:,None]
        direct=np.maximum(0,(n*incoming).sum(1))
        # Dense piled velvet turns as one mass. Lower corner kicks throw short, diagonal facets.
        phase=t*.165+1.5*np.sin(t*.047)+.34*np.sin(t*.13)+.42*np.sin(h*.014+t*.038)
        batten_shade=np.exp(-((pt[:,0]-30-.63*h)/138)**2)
        shade=24+13*(1-np.cos(phase))/2+(47+22*batten_shade)*direct**1.5 + 10*batten_shade
        shade+=5*np.sin(.033*t+.018*h)+3*np.sin(.3*t+.1*np.sin(h*.14))
        lifting=np.exp(-h/23)*(6+9*np.cos(phase))
        shade+=lifting
        # Light rakes the nap from the house right. Long stretches subside into untouched shadow.
        shade-=11*np.clip((h-24)/131,0,1)+9*np.exp(-((pt[:,0]+180)/105)**2)
        shade+=8*direct*np.exp(-((h-37)/72)**2)
        shade-=17*(1-batten_shade)*np.minimum(h/115,1)
        if detailed:
            # A cloth's weave and wrist-long side strokes turn with its sampled fold field.
            drift=(t+.5*np.sin(.045*h+.15*t)+.013*h)
            shade+=4*np.sin(drift*1.67+.44*np.cos(.081*h))+2*np.sin(drift*3.45)
            # A double cord is sewn into the weighted lower border. Its top stitch
            # disappears into successive folds and returns at grazing incidence.
            for level,width,strength in [(7.4,.62,-12),(8.0,.29,22),(8.8,.26,13),
                                          (9.45,.42,-10),(13.25,.30,16),(13.8,.30,-6)]:
                shade+=strength*np.exp(-((h-level-.27*np.sin(t*.11))/width)**2)*(.4+direct)
            nap=noise_field(rng,p.im.shape,16*p.S)[m]
            shade+=nap*(2+2*direct)
            for v,w,dec in [(1.1,.24,-18),(2.7,.30,16),(4.2,.35,-8),(4.8,.2,10)]:
                shade+=dec*np.exp(-((h-v)/w)**2)*(.4+direct)
        p.im[m]=np.uint8(np.clip(shade,8,160))
        if detailed:
            # Short and broad vertical passages; omit much of the lower seam in the fold hollows.
            for k in range(3400):
                s=rng.uniform(0,385);z=rng.uniform(1,236)
                z2=min(245,z+rng.uniform(1.2,21))
                hh=np.linspace(z,z2,9)
                tt=s+.12*np.sin(hh*.08+s)+rng.uniform(-.8,.8)*(hh-z)/(z2-z)
                pts=fabric(tt,hh,bank,gap)
                pos=p.project(pts)[4].astype(int)
                if not (1<pos[0]<p.w-1 and 1<pos[1]<p.h-1) or abs(ub[pos[1],pos[0]]-s)>2.2:continue
                v=int(p.im[pos[1],pos[0]])+rng.normal(0,9)
                p.line(pts,v,rng.uniform(.25,2.1),.18)
            for t0 in np.arange(0,320,1.3):
                if rng.random()<.48:continue
                tt=np.linspace(t0,t0+rng.uniform(.3,1.36),4)
                p.line(fabric(tt,tt*0+3,bank,gap),rng.uniform(55,108),.65)
        p.line(fabric(np.zeros(74),np.linspace(0,265,74),bank,gap),53,1.2)
