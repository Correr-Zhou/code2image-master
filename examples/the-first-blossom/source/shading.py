"""Model the fired surface and the shared illumination in relief coordinates."""
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter, zoom
from scipy.spatial import cKDTree
from geometry import camera, cells

def cast_visibility(height, scale, light):
    blocked=np.zeros_like(height)
    # A cone from each receiver towards the softbox centre. Its radius grows
    # with travel, producing a soft penumbra from a shared relief surface.
    maximum_travel=max(28,float(height.max())/light[2]*1.2)
    for dist in np.arange(.8,maximum_travel,.80):
        offset=(int(round(-light[1]*dist*scale)),int(round(-light[0]*dist*scale)))
        rise=np.roll(height,offset,(0,1))-height-light[2]*dist
        cover=np.clip(.5+rise/(.52+dist*.32),0,1)
        np.maximum(blocked,cover,out=blocked)
    return gaussian_filter(blocked,.44*scale)

def value_noise(shape,rng,spacing,scale):
    size=tuple(max(4,int(n/(spacing*scale))+3) for n in shape)
    samples=rng.normal(size=size).astype('f')
    return zoom(samples,(shape[0]/size[0],shape[1]/size[1]),order=3,prefilter=True)

def crazing(shape,scale,seed):
    # Contracting glaze breaks in irregular cells. Weak subsidiary seams are
    # kept only inside islands of higher residual strain.
    rng=np.random.default_rng(seed);hh,ww=shape
    wx=ww/scale;wy=hh/scale;step=32.
    gy,gx=np.mgrid[-1:int(wy/step)+2,-1:int(wx/step)+2];gx=gx.astype('f');gy=gy.astype('f')
    pts=np.c_[((gx+rng.uniform(-.45,.45,gx.shape))*step).ravel(),((gy+rng.uniform(-.45,.45,gy.shape))*step).ravel()]
    kt=cKDTree(pts);ridge=np.empty(shape,'f')
    for row in range(0,hh,80):
        iy,ix=np.mgrid[row:min(hh,row+80),:ww].astype('f')/scale
        px=ix+1.75*np.sin(.069*iy+.013*ix)+.60*np.sin(.191*ix-.088*iy)+.24*np.sin(.51*iy)
        py=iy+1.64*np.sin(.082*ix-.014*iy)+.68*np.sin(.141*iy+.094*ix)+.20*np.sin(.46*ix)
        d,ind=kt.query(np.c_[px.ravel(),py.ravel()],k=2)
        span=np.linalg.norm(pts[ind[:,1]]-pts[ind[:,0]],axis=1)
        edge=((d[:,1]**2-d[:,0]**2)/(2*span)).reshape(ix.shape)
        ridge[row:row+ix.shape[0]]=np.exp(-(edge/.32)**2)
    return ridge

def project_image(rgb,h,scale,cam,width):
    matrix,center,_=camera(cam); inv=np.linalg.inv(matrix[:,:2]); off=inv@matrix[:,2]
    height=width*9//16;out=np.zeros((height,width,3),np.uint8);top=float(h.max())+.7
    for y0 in range(0,height,64):
        iy,ix=np.mgrid[y0:min(y0+64,height),:width].astype('f')
        jx=(ix+.5)*1000/width-500;jy=(iy+.5)*1000/width-281.25
        wx0=center[0]+inv[0,0]*jx+inv[0,1]*jy;wy0=center[1]+inv[1,0]*jx+inv[1,1]*jy
        depth=np.full_like(wx0,top)
        for _ in range(int(top/2.8)+20):
            coords=[(wy0-off[1]*depth+110)*scale,(wx0-off[0]*depth+140)*scale]
            hit=map_coordinates(h,coords,order=1,mode='nearest',prefilter=False)
            depth-=np.minimum(2.8,np.maximum(0,(depth-hit)*.67))
        for ch in range(3):
            value=map_coordinates(rgb[:,:,ch],coords,order=1,mode='nearest',prefilter=False)
            out[y0:y0+iy.shape[0],:,ch]=np.clip(value+.5,0,255)
    return Image.fromarray(out)

def glaze(scene,params,cam,formal=True):
    h=scene.h;s=scene.s;seed=params['seed'];rng=np.random.default_rng(seed)
    n0=value_noise(h.shape,rng,85,s);n1=value_noise(h.shape,rng,20,s);n2=value_noise(h.shape,rng,4.6,s)
    grain=rng.normal(size=h.shape).astype('f')
    micro=value_noise(h.shape,rng,1.45,s)
    # A quiet hand-compressed clay field continues through the crop.
    rough=.28*n0+.18*n1+.055*n2+.015*micro
    h=gaussian_filter(h,.23*s)+rough
    ndy,ndx=np.gradient(h,1/s);norm=np.sqrt(ndx*ndx+ndy*ndy+1)
    l=np.array(params['light'],float);l/=np.linalg.norm(l)
    _,_,view=camera(cam);half=l+view;half/=np.linalg.norm(half)
    ndl=(-ndx*l[0]-ndy*l[1]+l[2])/norm
    ndh=np.maximum(0,(-ndx*half[0]-ndy*half[1]+half[2])/norm)
    shadow=cast_visibility(h,s,l)
    # Melted glaze settles into the change of concavity at a foot or incision.
    wide=gaussian_filter(h,3.6*s)-h
    fine=gaussian_filter(h,1.12*s)-h
    puddle=np.clip((.38*wide+.67*fine)*params['pooling'],0,1)
    ridge=np.clip(-.28*wide-.49*fine,0,1)
    field_color=n0*2.3+n1*1.3+n2*.50+micro*.23+grain*.33
    if formal:
        stress=np.clip(.3+.32*n0+.16*n1,0,.98)
        lines=crazing(h.shape,s,seed+9)*stress
    else: lines=0.
    p=scene.petal;w=scene.wood
    yy,xx=np.ogrid[:h.shape[0],:h.shape[1]];X,Y=cells(xx.astype('f'),yy.astype('f'),s)
    intensity=1.04-.07*np.clip((X*.6+Y*.55)/950,0,1)
    diffuse=.70+.42*np.maximum(ndl,0)+.075*np.minimum(ndl,0)
    diffuse=(diffuse-(.13+.20*np.maximum(ndl,0))*shadow)*intensity
    # Two tapered reflection bands are produced by one large, rectangular softbox.
    spec=.70*ndh**17+.53*ndh**88
    rgb=np.empty((*h.shape,3),'f')
    for ch in range(3):
        body=params['field'][ch]+field_color+p*params['petal_lift'][ch]+ridge*[17,13,9][ch]
        body-=puddle*[51,36,29][ch]+lines*[17,15,12][ch]
        body+=w*[-6,-3,-4][ch]
        rgb[:,:,ch]=body*diffuse+spec*[34.,32.,28.][ch]
    return rgb,h
