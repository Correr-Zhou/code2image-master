"""A depth-marched cloud surface and atmospheric sky. Coordinates use the station's metres."""
from math import sin,cos,sqrt,floor,exp,atan2
import numpy as np
from numba import njit,prange
@njit(cache=True)
def clamp(x):return min(1.,max(0.,x))
@njit(cache=True)
def h(i,j):
    k=(i*374761393+j*668265263)&0xffffffff
    k=((k^(k>>13))*1274126177)&0xffffffff
    return ((k^(k>>16))&0xffffff)/16777215.
@njit(cache=True)
def noise(x,y):
    i=floor(x);j=floor(y);u=x-i;v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v)
    return ((1-u)*h(i,j)+u*h(i+1,j))*(1-v)+((1-u)*h(i,j+1)+u*h(i+1,j+1))*v
@njit(cache=True)
def fb(x,z):
    return .54*noise(x,z)+.27*noise(2.04*x+7,2.04*z-4)+.125*noise(4.14*x,4.14*z)+.065*noise(8.29*x-15,8.29*z)
@njit(cache=True)
def height(x,z):
    x+=16*noise(x*.014+5,z*.014);z+=21*noise(x*.011,z*.011-10)
    broad=fb(x*.020,z*.029)
    rolls=abs(noise(x*.062+1,z*.06)*2-1)
    return -13.5+13*broad+2.8*(1-rolls)**1.5+1.1*noise(x*.18,z*.18)
@njit(cache=True,parallel=True)
def air(W,H,eye,right,up,look,tan_half,sun):
    pix=np.zeros((H,W,3),np.uint8)
    for iy in prange(H):
        for ix in range(W):
            sx=(2*(ix+.5)/W-1)*tan_half*W/H;sy=(1-2*(iy+.5)/H)*tan_half
            dx=look[0]+right[0]*sx+up[0]*sy;dy=look[1]+right[1]*sx+up[1]*sy;dz=look[2]+right[2]*sx+up[2]*sy
            norm=sqrt(dx*dx+dy*dy+dz*dz);dx/=norm;dy/=norm;dz/=norm
            dot=dx*sun[0]+dy*sun[1]+dz*sun[2]; hot=exp(-max(0.,1-dot)*6.5)
            top=1-exp(-max(0.,dy+.015)*4.8)
            rr=(233+17*hot)*(1-top)+(100+11*hot)*top
            gg=(165+37*hot)*(1-top)+(151+3*hot)*top
            bb=(138+21*hot)*(1-top)+(172+2*hot)*top
            solar=exp(-max(0.,1-dot)*1800)
            if dy>0:
                # Dry wind-stretched cirrus and ribbons lit more warmly toward the shallow sun.
                x=dx/max(.025,dy);z=dz/max(.025,dy)
                fc=fb(x*.33+5,z*2.46+4); mask=clamp((fc-.44)*3.5)*clamp(dy*17)*.45
                rr=rr*(1-mask)+(203+35*hot)*mask;gg=gg*(1-mask)+(165+27*hot)*mask;bb=bb*(1-mask)+(160+9*hot)*mask
            rr+=solar*45;gg+=solar*38;bb+=solar*21
            if dot>.999948:rr,gg,bb=255,243,196
            horizon=.008+.010*fb(atan2(dx,dz)*29,2)
            if dy<horizon:
                haze=clamp((horizon-dy)*45)
                rr=rr*(1-haze)+(202+25*hot)*haze;gg=gg*(1-haze)+(151+27*hot)*haze;bb=bb*(1-haze)+(151+15*hot)*haze
            if dy<-.001:
                t=max(.05,(eye[1]+.3)/(-dy));last=t
                # March conservatively toward the displaced surface, then locate its silhouette.
                for k in range(115):
                    x=eye[0]+dx*t;z=eye[2]+dz*t;y=eye[1]+dy*t
                    delta=y-height(x,z)
                    if delta<=.02:break
                    last=t;t+=max(.24,min(4.5+min(t,1100)*.024,delta/(.65-dy)))
                for k in range(5):
                    mid=(last+t)/2
                    if eye[1]+dy*mid>height(eye[0]+dx*mid,eye[2]+dz*mid):last=mid
                    else:t=mid
                x=eye[0]+dx*t;z=eye[2]+dz*t;hh=height(x,z)
                dd=.14+min(.7,t*.0009)
                nx=(height(x-dd,z)-height(x+dd,z))/(2*dd);nz=(height(x,z-dd)-height(x,z+dd))/(2*dd)
                nl=sqrt(1+nx*nx+nz*nz)
                illum=clamp(.39+(nx*sun[0]+nz*sun[2]+sun[1])/nl*1.24)
                occ=0.
                for dist in (1.3,3.,6.,13.):
                    occ+=clamp((height(x+sun[0]*dist,z+sun[2]*dist)-hh-sun[1]*dist)/(1.2+dist*.18))*.12
                illum=clamp(illum-occ+.13*fb(x*.26,z*.26))
                depth=clamp((hh+11)/8)
                cr=113+104*illum+15*depth;cg=132+59*illum+10*depth;cb=155+22*illum+9*depth
                fog=1-exp(-t/171)
                rr=cr*(1-fog)+(199+36*hot)*fog;gg=cg*(1-fog)+(154+30*hot)*fog;bb=cb*(1-fog)+(158+12*hot)*fog
            pix[iy,ix,0]=min(255,max(0,rr));pix[iy,ix,1]=min(255,max(0,gg));pix[iy,ix,2]=min(255,max(0,bb))
    return pix

