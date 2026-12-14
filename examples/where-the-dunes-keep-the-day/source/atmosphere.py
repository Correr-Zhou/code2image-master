"""Sky, sea and dunes in juxtaposed pastel masses, scumbles and wind tracery."""
import math,random
import numpy as np
from PIL import Image,ImageDraw
from land import rgb,mix,paper_field
from pigment import blend,delta,chalk,colour
from scene import ridge
def smooth(x,low,high):
    v=np.clip((x-low)/(high-low),0,1)
    return v*v*(3-2*v)

def masses(im,cam,dep,coords,warm,pal,seed):
    w,h=im.size
    r=np.random.default_rng(seed)
    u,v=np.meshgrid((np.arange(w,dtype=np.float32)+.5)/w,(np.arange(h,dtype=np.float32)+.5)/h)
    x,z=coords
    broad=paper_field(r,w,h,12,15)
    fog=paper_field(r,w,h,18,32)
    flake=paper_field(r,w,h,42,94)
    silk=paper_field(r,w,h,23,134)
    fine=paper_field(r,w,h,114,166)
    warp=.020*broad+.008*fog+.0025*flake+.0008*fine
    t=np.minimum(1,v/cam.horizon)
    sky=mix(rgb(pal['sky_high']),rgb('#c0b1c7'),np.clip(t*1.50-.05,0,1))
    sky=mix(sky,rgb(pal['sky_low']),smooth(t,.36,1)*(1-.3*u))
    sky=mix(sky,rgb('#f2b5a5'),.25*smooth(t,.37,.85)*(.5+.5*np.sin(6*u+2*v)))
    # A trailing bank broken into lobes, with a rosy lower seam and blue-violet body.
    # Unequal upper and lower rims let the light run only along parts of a cloud.
    clouds=[(.89,.026,.79,.072,-.09,'#787f9d','#deb7bc',.80),
            (.25,.070,.40,.041,-.077,'#8a93ae','#e4bbc0',.70),
            (.69,.143,.44,.027,-.054,'#a49bb2','#efc0b6',.81),
            (.12,.202,.33,.023,-.045,'#af9caf','#eabbaf',.73),
            (.49,.245,.36,.014,-.065,'#bd9fad','#f3c1ad',.66),
            (.05,.328,.39,.012,-.023,'#c8a4ac','#f6c6a8',.65),
            (.825,.271,.27,.011,-.052,'#c9a5ae','#f0c0ac',.57)]
    for i,(cx,cy,L,rad,slope,c,light,pressure) in enumerate(clouds):
        wx=(u-cx)/L
        wave=.010*np.sin(u*11+i*2)+.007*np.sin(u*19+i)
        mid=cy+slope*(u-cx)+wave
        radius=rad*np.maximum(0,1-wx*wx)**.64*(1+.24*fog+.12*flake)
        d=v-mid+warp*(1 if i<3 else .47)
        edge=radius-abs(d)
        alpha=smooth(edge+.007,0,.011)*smooth(1-abs(wx),0,.20)*pressure*np.clip(.8+.22*fog+.18*silk,0,1)
        sky=mix(sky,rgb(c),alpha)
        rim=np.exp(-((d-radius+.004)/(.0057 if i<3 else .0035))**2)*smooth(1-abs(wx),0,.21)
        sky=mix(sky,rgb(light),rim*(.38+.24*fog)*pressure)
    sky+=(broad*2.3+silk*2.9+flake*1.5)[...,None]
    sea_y=cam.horizon-.006
    sea=mix(rgb('#8999aa'),rgb('#8298aa'),np.clip((v-sea_y)*30,0,1))
    sea=mix(sea,rgb('#d2bac0'),.36*(1-u))
    sea+=(silk*4+flake*2)[...,None]
    air=np.where((v>sea_y)[...,None],sea,sky)
    base=np.asarray(im,dtype=np.float32)
    crest=np.argmax((dep<19),axis=0)/h
    down=v-crest[None,:]
    # Cool undercolour rises in wind-smoothed flutes across the warm plane.
    ds=z-ridge(x)
    ribbon=np.sin((ds*.94+.19*x)+.53*np.sin(x*.96)+fog*.48)
    amber=np.clip(warm*(.64+.30*ribbon+.20*fog),0,1)
    base=mix(base,rgb('#f2c196'),amber*.61)
    ochre_shadow=smooth(-ribbon+.4*fog+.25*flake,.19,1.18)
    base=mix(base,rgb('#bd8892'),warm*ochre_shadow*.33)
    edgeglow=np.exp(-((down-.010-.006*fog)/(.018+.014*(1-u)))**2)*warm
    base=mix(base,rgb('#f1c995'),edgeglow*.43)
    # Different intervals of sand retain blue, plum, pink and ochre underpainting.
    ribbon2=np.sin(z*2.6+x*.80+1.17*np.sin(x*.8-z*.67)+.54*fog)
    cool=(1-warm)*np.clip((25-z)/14,0,1)
    base=mix(base,rgb('#8387a7'),cool*smooth(ribbon2+.58*broad,-.1,1.5)*.52)
    base=mix(base,rgb('#b899a7'),cool*smooth(-ribbon2+.35*flake,.13,1.3)*.37)
    base+=(2.7*broad+2.95*fog+2.0*flake+2.3*silk+1.35*fine)[...,None]
    distant=np.clip((z-17)/12,0,1)
    base=mix(base,rgb('#7f8fa4'),distant*(.27+.16*silk))
    far=(dep<999)&(z>24)
    crest_far=np.argmax(far,axis=0)/h
    rise=np.maximum(0,v-crest_far[None,:])
    hazy=np.exp(-((rise-.008)/.022)**2)
    base=mix(base,rgb('#b3a4b3'),far*(.16+.31*hazy))
    # A long, pale sand edge separates the far dune from the grazing waterline.
    base=mix(base,rgb('#d2b5b1'),far*.28*np.exp(-(rise/.0035)**2))
    final=np.where((dep<999)[...,None],base,air)
    return Image.fromarray(final.clip(0,255).astype('uint8')),crest

def texture(im,dep,cam,warm,crest,seed,pressure):
    w,h=im.size; sh,sw=dep.shape
    k=w/1280
    r=random.Random(seed+27)
    d=ImageDraw.Draw(im,'RGBA')
    ref=im.copy().load()
    def fields(x,y):
        ix=min(sw-1,max(0,int(x*sw/w))); iy=min(sh-1,max(0,int(y*sh/h)))
        dist=dep[iy,ix];heat=warm[iy,ix]
        kind=2 if dist<995 else 1 if y/h>cam.horizon-.006 else 0
        return kind,dist,heat,ix
    # A run of neighbouring marks is made with the same stick, then the stick changes.
    sky_col=['#8796b2','#9ea8bd','#b2a5ba','#d5b0bc','#e8bcad','#f7d0b6']
    sand_col=['#76869d','#a093ad','#c094a2','#b78288','#d7a782','#f6c99c','#e9b49b','#b39a98']
    for layer,(groups,base_len,base_w,amin,amax) in enumerate([
            (610,37,6,27,75),(1300,18,3.3,38,102),(1850,8,1.45,30,108)]):
        for j in range(groups):
            cx=r.uniform(-12,w+12);cy=r.uniform(-14,h+14)
            kd,dp,hot,ix=fields(cx,cy)
            hue=r.choice(sky_col if kd==0 else sand_col)
            lengths=r.uniform(.56,1.66)
            if kd==2:
                angle=(crest[min(sw-1,ix+5)]-crest[max(0,ix-5)])*(sh/10)*.55
                angle+=.10*math.sin(cx/w*7+cy/h*12)+r.uniform(-.12,.10)
                lengths*=min(1.3,max(.46,9/max(1,dp)))
            elif kd==0:
                angle=r.uniform(-.075,-.012)
                lengths*=r.uniform(.95,1.6)
            else:
                angle=r.uniform(-.015,.009);lengths*=.75
            n=r.randrange(3,11)
            for _ in range(n):
                x=cx+r.gauss(0,base_len*1.18*k*lengths)
                y=cy+(x-cx)*angle+r.gauss(0,(base_w*1.80+layer)*k)
                if not(0<=x<w and 0<=y<h):continue
                kind,_,_,_=fields(x,y)
                if kind!=kd:continue
                c=ref[int(x),int(y)]
                ti=r.uniform(.15,.37 if kd!=0 else .28)
                c=delta(blend(c,rgb(hue),ti),r.uniform(-10,12))
                wide=base_w*r.uniform(.42,1.42)*k*(.40 if kd==1 else 1)
                chalk(d,r,x,y,base_len*k*lengths*r.uniform(.38,1.5),wide,angle+r.gauss(0,.04),c,r.uniform(amin,amax)*pressure)
    # Shallow ripples sit within patches of shelter. Their taper and spacing follow the turn.
    for group in range(64):
        cx=r.uniform(-.04,1.03)*w;cy=r.uniform(.41,1.03)*h
        kd,dp,hot,ix=fields(cx,cy)
        if kd!=2 or dp>22:continue
        spread=r.uniform(19,88)*k
        count=r.randrange(4,21)
        curve=r.uniform(-.11,.13)
        theta=r.uniform(-.20,.075)
        for line in range(count):
            yy=cy+line*r.uniform(1.1,1.7)*k
            center=cx+math.sin(line*.15)*spread*.32
            for q in range(r.randrange(3,10)):
                shift=r.gauss(0,spread*.51)
                x=center+shift
                y=yy+shift*theta+curve*shift**2/spread
                if not(0<=x<w and 0<=y<h):continue
                kd,dd,_,_=fields(x,y)
                if kd!=2 or abs(dd-dp)>2.4:continue
                co=ref[int(x),int(y)]
                chalk(d,r,x,y,k*r.uniform(2,14),k*r.uniform(.55,1.35),theta+2*curve*shift/spread,delta(co,r.choice([-25,-17,18,29])),r.uniform(33,96)*pressure)
    # Long, low, broken wave crests describe the narrow sliver of water at left.
    for i in range(110):
        x=r.uniform(0,w*.40); y=r.uniform((cam.horizon-.006)*h,(cam.horizon+.07)*h)
        if fields(x,y)[0]!=1:continue
        co=ref[int(x),int(y)]
        chalk(d,r,x,y,r.uniform(2,27)*k,r.uniform(.29,.72)*k,0,blend(co,rgb('#ffebe0'),r.uniform(.22,.52)),r.randrange(85,158))
