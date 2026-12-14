"""Camera and light visibility for the worked plate."""
from pathlib import Path
import ctypes as ct
import tempfile,subprocess,os
import numpy as np
from geometry import *

def renderer():
    cpp=Path(__file__).with_name('raster.cpp')
    folder=Path(tempfile.gettempdir())/'midnight_native'
    folder.mkdir(exist_ok=True)
    import hashlib
    lib=folder/(hashlib.sha256(cpp.read_bytes()).hexdigest()[:18]+'.so')
    if not lib.exists():
        tmp=str(lib)+str(os.getpid())
        subprocess.run(['g++','-O3','-std=c++17','-fPIC','-shared',str(cpp),'-o',tmp],check=True)
        os.replace(tmp,lib)
    func=ct.CDLL(str(lib)).raster
    func.argtypes=[ct.c_void_p,ct.c_void_p,ct.c_int,ct.c_int,ct.c_int,ct.c_void_p,ct.c_void_p,ct.c_int]
    return func

def raster(v,f,orientation,scale,at,w,h,attrs,func):
    proj=np.empty((len(v),10),dtype='f')
    coords=v[:,:3]@orientation.T
    proj[:,0]=at[0]+coords[:,0]*scale
    proj[:,1]=at[1]-coords[:,1]*scale
    proj[:,2]=coords[:,2]
    if attrs:
        proj[:,3:9]=v[:,3:9]
    depth=np.full((h,w),-1e4,'f')
    maps=np.zeros((h,w,6),'f') if attrs else np.empty(1,'f')
    func(proj.ctypes.data,f.ctypes.data,len(f),w,h,depth.ctypes.data,maps.ctypes.data,6 if attrs else 0)
    return depth,maps

def paint(d,cam,w,h,p,formal=False):
    verts=np.vstack(d.vertices).astype('f')
    faces=np.vstack(d.faces).astype('i')
    func=renderer()
    orient=axes(cam.az,cam.el).astype('f')
    light=axes(p["light_azimuth"],p["light_elevation"]).astype('f')
    shadows,waste=raster(verts,faces,light,180,(720,720),1440,1440,False,func)
    scale=w/cam.span
    anchor=(w*cam.cx,h*cam.cy)
    depths,attrs=raster(verts,faces,orient,scale,anchor,w,h,True,func)
    tone=np.zeros((h,w),'f')
    ids=np.rint(attrs[:,:,5]).astype('i')
    for y0 in range(0,h,128):
        sl=slice(y0,min(y0+128,h))
        xx,yy=np.meshgrid((np.arange(w,dtype='f')-anchor[0])/scale,(anchor[1]-np.arange(y0,min(y0+128,h),dtype='f'))/scale)
        pos=xx[:,:,None]*orient[0]+yy[:,:,None]*orient[1]+depths[sl,:,None]*orient[2]
        cast=pos@light.T
        sx=(720+180*cast[:,:,0]).astype('i')
        sy=(720-180*cast[:,:,1]).astype('i')
        shadow=0
        for dx,dy in [(-3,1),(0,-3),(2,3),(3,-1),(-2,-2),(0,0)]:
            z=shadows[np.clip(sy+dy,0,1439),np.clip(sx+dx,0,1439)]
            shadow=shadow+(cast[:,:,2]+.024>z).astype('f')/6
        norm=unit(attrs[sl,:,:3])
        u,v=attrs[sl,:,3],attrs[sl,:,4]
        mat=ids[sl]
        X,Y,Z=pos.transpose(2,0,1)
        radius=np.hypot(u,v)
        polar=np.arctan2(v,u)
        facing=np.clip(norm@light[2],0,1)
        reflected=2*np.sum(norm*orient[2],axis=2)[:,:,None]*norm-orient[2]
        high=exp(-((1-np.clip(reflected@light[2],-1,1))/.115)**1.5)
        broad=exp(-((1-np.clip(reflected@unit([-.62,-.27,.74]).astype('f'),-1,1))/.36)**2)
        beam=exp(-.22*(X+.6)**2-.27*(Y+.20)**2)
        metal=(.045+.19*facing*shadow+.24*broad*(.5+.5*shadow)+.56*high*shadow)*(.45+.55*beam)
        metal*=.88+.12*cos(polar*2+.4)
        rim=np.clip((radius-.88)*14,0,1)
        cloth=(.007+.044*beam*(.25+.75*shadow)*(.24+.76*facing**2)+
               .28*beam*np.clip(1-norm[:,:,2],0,1)**.68*shadow)
        wood=(.009+.022*beam)*(.87+.13*sin(24*Y+2*cos(1.4*X)))
        catching=exp(-((np.angle(exp_complex(polar-1.92)))/.64)**2)
        half_light=.020+.062*exp(-((u+.46+.17*v)/.58)**2)*(.6+.4*v*v)
        lid=half_light+rim*(.019+.80*catching)*(.48+.52*facing)
        cloth+=.14*exp(-.34*(X+.75)**2-.23*(Y+.6)**2)*shadow*(.22+.78*np.clip((1-norm[:,:,2])*5,0,1))
        # Local optical contact on the nap beneath the wheel.
        gx,gy=p['loose_xy']
        cloth*=1-.74*exp(-((X-gx-.017)/.143)**2-((Y-gy-.01)/.13)**2)
        metal*=.85+.43*exp(-.9*(X+.44)**2-1.6*(Y+.17)**2)
        local=np.select([mat==1,mat==2,mat==3,mat==4,mat==5,mat==6,mat==7,mat==8],
                [wood,cloth,metal*1.1,lid,metal*.95,metal*.72,metal*.52,metal*1.00+.155*beam],default=metal)
        if formal:
            from finish import surfaces
            local=surfaces(local,mat,u,v,X,Y,Z,norm,metal,facing,beam,shadow,high,broad,p)
        tone[sl]=np.maximum(0,local)
    return tone,ids

def exp_complex(x):
    return np.cos(x)+1j*np.sin(x)

