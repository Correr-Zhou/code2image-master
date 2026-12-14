"""Visible water levels, sloping bunds, and their local pigment and reflections."""
import numpy as np
import cv2
from spatial import basin, smooth
from pigment import sky_sample, pigment_noise, nfield, rgb, mix

class Fields:
    def __init__(self,step):
        self.step=step;self.dx=.085;self.x0=-132.;self.z0=-27.
        x=np.arange(self.x0,132,self.dx,dtype='f')[None,:]
        z=np.arange(self.z0,170,self.dx,dtype='f')[:,None]
        # Small differences in the cut earth survive at the waterline.
        self.heights=np.float32(basin(x,z)+.015*np.sin(.57*x+.71*z)*np.cos(.36*z)+.008*np.sin(1.7*x+.61*z)+.0043*np.sin(3.8*z-2.1*x))
    def sample(self,x,z):
        return cv2.remap(self.heights,np.float32((x-self.x0)/self.dx),np.float32((z-self.z0)/self.dx),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    def point(self,x,z):
        return float(self.heights[int(round((z-self.z0)/self.dx))%self.heights.shape[0],int(round((x-self.x0)/self.dx))%self.heights.shape[1]])
    def view(self,cam):
        rx,ry,rz=cam.rays();shape=(cam.h,cam.w)
        pl=np.full(shape,-20,dtype='f');kind=np.zeros(shape,'B')
        course=np.zeros(shape,'f')
        for k in range(14):
            for frac in [.12,.31,.50,.69,.88,1.0,1.095]:
                hh=(k-1+frac)*self.step
                if hh>=cam.eye[1]:continue
                t=(hh-cam.eye[1])/np.minimum(ry,-.0001)
                z=cam.eye[2]+rz*t
                valid=(ry<0)&(t>0)&(z<160)
                rows=np.where(valid.any(axis=1))[0]
                if not rows.size:continue
                sl=slice(rows[0],rows[-1]+1)
                x=cam.eye[0]+rx[sl]*t[sl];z=z[sl]
                f=self.sample(x,z)-k*self.step
                dif=(f>=-.057*(1-frac))*valid[sl]&(z<154+5*np.sin(x*.1))
                rim=.044+.014*np.sin(.51*x+.21*z)+.008*np.cos(.63*z-.21*x)
                if frac>1:dif&=(f<rim*.74)
                pl[sl][dif]=hh
                course[sl][dif]=frac
                kind[sl][dif]=(3 if frac>1 else (np.where(f[dif]<rim[dif],3,1) if frac==1 else 2))
        t=(pl-cam.eye[1])/np.minimum(ry,-.0001)
        x=(cam.eye[0]+rx*t).clip(-132,132)
        z=(cam.eye[2]+rz*t).clip(-27,165)
        return (rx,ry,rz,pl,kind,x,z),course

def paint_fields(g,course,fields,env,p):
    rx,ry,rz,pl,k,x,z=g
    az=np.arctan2(rx,rz);el=np.arctan2(ry,np.hypot(rx,rz))
    pal=p['palette'];shape=k.shape;scale=k.shape[1]/2560
    sky=sky_sample(env,az,el)
    refl=sky_sample(env,az,-el)
    # Cooler deep sky and a little dissolved silt below the mirror.
    refl*=rgb([.932,.952,.962])
    refl=mix(refl,rgb([131,164,153]),(.064+.065*smooth((-el-.13)/.35)))
    zview=np.maximum(z,0)
    n= pigment_noise(shape,180*scale,p['seed']+12)
    m=nfield(shape,42*scale,17*scale,p['seed']+122)
    fray=nfield(shape,7*scale,4*scale,p['seed']+118)
    # Reflecting ray from a level sheet either sees sky or meets the next
    # terrace. Paint that narrow reflected wall only on the visible water.
    rise=fields.step/np.maximum(.02,-ry)
    reflected_height=fields.sample(x+rx*rise,z+rz*rise)
    blocked=smooth((reflected_height-(pl+fields.step))/.039+.4)*(k==1)
    refl=mix(refl,rgb([88,109,104]),blocked*(.34+.08*n)*np.exp(-zview/94))
    color=np.where((k>0)[...,None],refl,sky)
    dx=(fields.sample(x+.25,z)-fields.sample(x-.25,z))*2
    dz=(fields.sample(x,z+.25)-fields.sample(x,z-.25))*2
    norm=np.sqrt(dx*dx+dz*dz+.011)
    light=np.clip((-.49*dx-.85*dz+.11*.19)/norm,0,1)
    slit=smooth((m*.63+n*.62+.15*np.sin(1.71*x-.64*z)-.19)/.5)
    soil=rgb(pal['earth'])
    earth=mix(soil+rgb([-23,-8,9]),soil+rgb([66,45,27]),(.24+.44*light+.28*slit))
    earth=mix(earth,rgb([108,118,80]),.12+.22*smooth((course-.44)/.55)*smooth(m+.6))
    earth+=(11.0*n+6*m+3.2*fray)[...,None]
    turf=rgb(pal['grass'])
    grass=mix(turf+rgb([-44,-34,-16]),turf+rgb([48,26,16]),(.22+.38*light+.20*n+.21*slit).clip(0,1))
    grass+=(n*10+m*5+fray*3.5)[...,None]
    color[k==2]=earth[k==2];color[k==3]=grass[k==3]
    # Haze follows depth and thins just over the crowns of the high spurs.
    dist=smooth((zview-20)/129)
    vapor=(.13+.54*np.exp(-((pl-3.15)/1.65)**2)+.13*np.sin(az*13+.8))*dist*p['mist_density']
    fog=(.14*dist+vapor+.10*smooth((zview-65)/70)).clip(0,.89)*(k!=0)
    color=mix(color,rgb([230,221,198]),fog)
    return np.uint8(color.clip(0,255))
