"""Project heightfield sections and mix pigment for large colour masses."""
import numpy as np
from PIL import Image
from scene import height, normal, ridge, COLONIES
def rgb(value):
    return np.array([int(value[k:k+2],16) for k in (1,3,5)],dtype=np.float32)
def mix(a,b,t):
    u=np.clip(t,0,1)
    if not np.isscalar(u): u=u[...,None]
    return a*(1-u)+b*u
def paper_field(rng,w,h,nx,ny):
    v=rng.integers(0,256,(ny,nx),dtype=np.uint8)
    return np.asarray(Image.fromarray(v).resize((w,h),Image.Resampling.BICUBIC),np.float32)/127.5-1.
def ground_map(camera,w,h):
    us=(np.arange(w)+.5)/w
    ds=np.geomspace(.55,83,970)
    x,z=camera.section(us[None,:],ds[:,None])
    yy=(camera.horizon-camera.focal*(16/9)*(height(x,z)-camera.eye)/ds[:,None])*h
    py=np.arange(h)+.5
    dep=np.empty((h,w),np.float32)
    for col in range(w):
        line=yy[:,col]
        visible=(line < np.minimum.accumulate(np.r_[h*100,line[:-1]]))
        dep[:,col]=np.interp(py,line[visible][::-1],ds[visible][::-1],left=1000,right=.55)
    return camera.section(us.astype(np.float32)[None,:],dep),dep

def lay_in(camera,w,h,pal):
    u,v=np.meshgrid((np.arange(w,dtype=np.float32)+.5)/w,(np.arange(h,dtype=np.float32)+.5)/h)
    rng=np.random.default_rng(771)
    horiz=camera.horizon
    t=np.clip(v/horiz,0,1)**.93
    top=mix(rgb(pal['sky_high']),rgb('#9396b6'),.28*u)
    sky=mix(top,rgb('#e0bac2'),np.minimum(t*1.2,1.))
    sky=mix(sky,rgb(pal['sky_low']),np.clip((t-.52)/.48,0,1)*(1-.46*u))
    # Separate banks of vapour interrupt the smooth twilight field.
    noise=paper_field(rng,w,h,16,26)
    soft=paper_field(rng,w,h,9,42)
    for cy,cx,length,thickness,col,pressure,tilt in [
        (.15,.82,.39,.032,'#878ba5',.55,-.073),
        (.07,.52,.36,.020,'#aba5bc',.48,-.11),
        (.26,.11,.37,.020,'#b899a9',.55,-.044),
        (.295,.32,.39,.009,'#f8c9b1',.69,-.031),
        (.21,.61,.26,.010,'#d2a4b0',.57,-.055)]:
        dy=v-(cy+(u-cx)*tilt+.008*noise+.009*np.sin(6*u+cx*4))
        amt=np.exp(-(dy/thickness)**2-((u-cx)/length)**4)*np.clip(.65+.45*soft+.13*noise,.1,1)*pressure
        sky=mix(sky,rgb(col),amt)
    sky+=noise[...,None]*1.5
    # Level marine horizon partly concealed by the distant dunes.
    hy=horiz-.006
    sea=mix(rgb('#9296aa'),rgb('#919ead'),np.minimum((v-hy)*70,1))
    sea=mix(sea,rgb('#d6bac1'),.22*(1-u))
    a=np.where((v>hy)[...,None],sea,sky)
    (x,z),dep=ground_map(camera,w,h)
    nx,ny,nz=normal(x,z)
    illumination=np.clip(-.68*nx+.15*ny-.72*nz,0,1)
    offset=z-ridge(x)
    main=np.exp(-((offset+2.2)/5.4)**4)
    warm=main*np.clip(.24+illumination*1.35+.23*np.tanh(x*.48),0,1)
    cool=mix(rgb(pal['near_shadow']),rgb(pal['far_shadow']),np.clip((dep-2)/23,0,1)**.64)
    dune=mix(cool,rgb('#c39a9a'),np.clip(.06+illumination*.9+.21*np.exp(-((z-8)/3.8)**2),0,1))
    dune=mix(dune,rgb(pal['sand_warm']),warm*.94)
    glaze=(.5+.5*np.sin(z*1.45+x*.28+1.2*np.sin(x*.58)))*(.045+warm*.14)
    dune=mix(dune,rgb('#f5c68e'),glaze)
    dune=mix(dune,rgb('#778aa0'),np.clip((z-17)/12,0,1)*.56)
    dune=mix(dune,rgb('#999cae'),np.clip((z-28)/18,0,1)*.65)
    turf=np.zeros((h,w),np.float32)
    for gx,gz,rx,rz,hh,n in COLONIES:
        g=np.exp(-(((x-gx)/(rx*1.15))**2+((z-gz)/(rz*.85))**2)*1.2)
        turf=np.maximum(g,turf)
    dune=mix(dune,rgb('#585b6c'),turf*.45)
    a=np.where((dep<999)[...,None],dune,a)
    return Image.fromarray(a.clip(0,255).astype('uint8')),dep,(x,z),warm
