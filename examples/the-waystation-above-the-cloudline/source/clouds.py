"""Soft light transport through a shallow bank of cloud above the trestle feet."""
from math import floor,exp,sqrt,atan2,sin
import numpy as np
from numba import njit,prange
from atmosphere import noise,fb,clamp,h

@njit(cache=True)
def n3(x,y,z):
    iy=floor(y);v=y-iy;v=v*v*(3-2*v)
    return noise(x+19.23*iy,z+7.71*iy)*(1-v)+noise(x+19.23*(iy+1),z+7.71*(iy+1))*v

@njit(cache=True)
def mass(x,y,z,offset):
    # Large thermals share a low deck; smaller three-dimensional lobes break their margins.
    y-=offset
    w=noise(x*.018+77,z*.018-9)
    a=n3(x*.036+w*.72,y*.055+4,z*.041)
    b=n3(x*.090+14,y*.11,z*.104+a*1.3)
    c=n3(x*.212+b*.6,y*.22+17,z*.204)
    e=n3(x*.49,y*.55,z*.47)
    ridge=1-abs(2*b-1)
    px=x*.165+.76*c; pz=z*.155+.66*b
    iss=floor(px);jss=floor(pz);cd=2.
    for ii in range(iss-1,iss+2):
        for jj in range(jss-1,jss+2):
            ox=px-ii-.13-.74*h(ii,jj);oz=pz-jj-.13-.74*h(ii+180,jj-360)
            cd=min(cd,ox*ox+oz*oz)
    puff=sqrt(max(0.,1.-min(1.,cd*1.42)))
    micro=n3(x*1.23+13,y*1.17,z*1.15)
    top=-16.8+a*13.7+b*4.5+ridge*1.1+c*3.0+e*1.28+2.35*puff+.52*micro
    return clamp((top-y)*.45)

@njit(cache=True,parallel=True)
def volume(W,H,eye,right,up,look,tan_half,sun,offset):
    pix=np.zeros((H,W,3),np.uint8)
    for iy in prange(H):
        for ix in range(W):
            sx=(2*(ix+.5)/W-1)*tan_half*W/H;sy=(1-2*(iy+.5)/H)*tan_half
            dx=look[0]+right[0]*sx+up[0]*sy;dy=look[1]+right[1]*sx+up[1]*sy;dz=look[2]+right[2]*sx+up[2]*sy
            norm=sqrt(dx*dx+dy*dy+dz*dz);dx/=norm;dy/=norm;dz/=norm
            dot=dx*sun[0]+dy*sun[1]+dz*sun[2]
            az=atan2(dx,dz);hot=exp(-max(0.,1-dot)*5.8)
            top=1-exp(-max(0.,dy)*5.45);warm=exp(-max(0.,dy)*15)
            rr=(207+45*hot)*(1-top)+(71+16*hot)*top
            gg=(150+36*hot)*(1-top)+(127+9*hot)*top
            bb=(144+8*hot)*(1-top)+(153+4*hot)*top
            # Sheared dry cirrus occupies broken horizontal runs with a quiet opening around the disk.
            field=fb(az*8.2+.9*sin(dy*10),dy*82+5*noise(az*2.7,dy*8))
            cir=clamp((field-.49)*3.5)*clamp(dy*11)*(.51-.22*hot)
            rr=rr*(1-cir)+(188+43*hot)*cir;gg=gg*(1-cir)+(161+19*hot)*cir;bb=bb*(1-cir)+(162+5*hot)*cir
            halo=exp(-max(0.,1-dot)*190); glow=exp(-max(0.,1-dot)*1850)
            rr+=halo*20+glow*20;gg+=halo*17+glow*21;bb+=halo*5+glow*9
            if dot>.999968:rr,gg,bb=255,243,195
            distant=.006+.006*noise(az*32,8)+.002*noise(az*89,21)
            shore=clamp((distant-dy)*820)
            hr=180+54*hot;hg=150+20*hot;hb=160-4*hot
            rr=rr*(1-shore)+hr*shore;gg=gg*(1-shore)+hg*shore;bb=bb*(1-shore)+hb*shore
            if dy<-.008:
                t=max(0.,(eye[1]-4.-offset)/(-dy))
                # Horizon merges into one deep column; nearer cloud is integrated in many short segments.
                trans=1.;red=0.;green=0.;blue=0.
                t+=h(ix,iy)*(.30+min(t,200)*.008)
                for step in range(155):
                    if t>340 or trans<.009:break
                    ds=.34+min(t,200)*.014
                    x=eye[0]+dx*t;y=eye[1]+dy*t;z=eye[2]+dz*t
                    den=mass(x,y,z,offset)
                    if den>.002:
                        # Self-occlusion of the low warm beam; reflected cool fill persists in the lee.
                        shadow=mass(x+2.4*sun[0],y+2.4*sun[1],z+2.4*sun[2],offset)*.57
                        shadow+=mass(x+7*sun[0],y+7*sun[1],z+7*sun[2],offset)*.84
                        shadow+=mass(x+17*sun[0],y+17*sun[1],z+17*sun[2],offset)*.95
                        sunlight=exp(-shadow*1.42)
                        high=clamp((y-offset+10.5)*.15)
                        skin=clamp(1.-den)*.65+.45*n3(x*.42,y*.46,z*.43)
                        cr=79+31*high+116*sunlight+13*skin;cg=99+26*high+76*sunlight+11*skin;cb=131+15*high+37*sunlight+10*skin
                        haze=1-exp(-t/185)
                        cr=cr*(1-haze)+hr*haze;cg=cg*(1-haze)+hg*haze;cb=cb*(1-haze)+hb*haze
                        alpha=1-exp(-den*ds*.76)
                        red+=trans*alpha*cr;green+=trans*alpha*cg;blue+=trans*alpha*cb
                        trans*=1-alpha
                    elif y>offset-.4:ds*=1.7
                    t+=ds
                rr=rr*trans+red;gg=gg*trans+green;bb=bb*trans+blue
            grain=(h(ix+977,iy+457)-.5)*1.4
            pix[iy,ix,0]=min(255,max(0,rr+grain));pix[iy,ix,1]=min(255,max(0,gg+grain));pix[iy,ix,2]=min(255,max(0,bb+grain))
    return pix

