"""Project translucent curved blades on the paper and integrate UV exposure."""
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from geometry import blade, contact_projection
from lamina import tissue


def surface_charts(xy, z, incidence, u, r, shape):
    """Interpolate intrinsic coordinates on both orientations of a folded sheet.

    A translucent return can occupy the same light ray as an outgoing face.
    Keep them separately so their transmissions multiply at that paper pixel.
    """
    charts=[np.zeros((4,*shape),dtype='float32') for _ in range(2)]
    packed=np.stack((u,r,z,incidence),axis=-1)
    flat_xy=xy.reshape(-1,2)
    flat_p=packed.reshape(-1,4)
    n=u.shape[1]
    rows,cols=np.indices((u.shape[0]-1,n-1))
    a=(rows*n+cols).ravel()
    tris=np.concatenate((np.stack([a,a+1,a+n+1],1),np.stack([a,a+n+1,a+n],1)))
    for ids in tris:
        v=flat_xy[ids]
        a,b,c=v; e=b-a; f=c-a
        det=e[0]*f[1]-e[1]*f[0]
        if abs(det)<.001:continue
        l,t=np.maximum(np.ceil(np.min(v,axis=0)).astype(int),0)
        right,bot=np.minimum(np.floor(np.max(v,axis=0)).astype(int)+1,[shape[1],shape[0]])
        if l>=right or t>=bot:continue
        x=np.arange(l,right)[None,:]-a[0];y=np.arange(t,bot)[:,None]-a[1]
        wb=(x*f[1]-y*f[0])/det;wc=(y*e[0]-x*e[1])/det
        inside=(wb>=-1e-7)&(wc>=-1e-7)&(wb+wc<=1.0000001)
        if not inside.any():continue
        bi,ci=wb[inside],wc[inside]
        p=flat_p[ids]
        vals=p[0,:,None]+(p[1]-p[0])[:,None]*bi+(p[2]-p[0])[:,None]*ci
        chart=charts[int(det<0)][:,t:bot,l:right]
        chart[:,inside]=vals
    return charts


def leaf_exposure(leaf,config,scale,canvas):
    """Accumulate the locally sharp and dispersed contact negatives.

    Each fragment has sheet height and an incident-light path length. Project
    from the source to the receiver. A finite angular source spreads high
    fragments over a larger penumbra than the tissue pressed to the coating.
    """
    u,r=np.meshgrid(np.linspace(-1,1,193),np.linspace(.0001,1,19))
    pts=blade(leaf,u,r,True)
    uv=contact_projection(pts,config['camera'],config['light'])*scale
    du=np.gradient(pts,axis=1);dr=np.gradient(pts,axis=0)
    n=np.cross(du,dr)
    norm=np.maximum(.000001,np.linalg.norm(n,axis=-1))
    ray=np.array([-config['light'][0],-config['light'][1],1.0])
    cosine=np.abs(n@ray)/(norm*np.linalg.norm(ray))
    pathlength=1/np.clip(cosine,.30,1)
    margin=int(np.ceil(4+scale*np.max(pts[...,2])*config['penumbra']*4))
    origin=np.maximum(0,np.floor(np.min(uv,axis=(0,1))).astype(int)-margin)
    end=np.minimum([canvas.shape[1],canvas.shape[0]],np.ceil(np.max(uv,axis=(0,1))).astype(int)+margin+1)
    w,h=end-origin
    local=canvas[origin[1]:end[1],origin[0]:end[0]]
    charts=surface_charts(uv-origin,pts[...,2],pathlength,u,r,(h,w))
    tex=tissue(leaf,config['vein_strength']); th,tw=tex.shape
    for angular,radial,height,incidence in charts:
        covered=incidence>0
        if not covered.any():continue
        density=map_coordinates(tex,[radial*(th-1),(angular+1)*.5*(tw-1)],order=1)
        opacity=(1-np.exp(-density*incidence))*covered
        # Blend between neighboring height kernels to avoid cutout layers.
        bounds=np.array([0,2,6,13,24,39,59,86])
        visible=np.zeros_like(opacity)
        for k,z in enumerate(bounds):
            lower=bounds[max(0,k-1)];upper=bounds[min(k+1,len(bounds)-1)]
            weight=np.where(height<z,(height-lower)/max(1,z-lower),
                            (upper-height)/max(1,upper-z))
            if k==0:weight=np.maximum(weight,(height==0)*1.)
            if k==len(bounds)-1:weight=np.where(height>=z,1,weight)
            weighted=opacity*np.clip(weight,0,1)
            if not weighted.any():continue
            spread=np.hypot(.30*scale,config['penumbra']*z*scale)
            visible+=gaussian_filter(weighted,spread)
        local*=1-np.clip(visible,0,.9995)
