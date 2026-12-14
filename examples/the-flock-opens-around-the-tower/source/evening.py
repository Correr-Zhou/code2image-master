"""Paint the town and the thin illuminated edges of high cloud shelves."""
import math
import numpy as np
from PIL import ImageDraw

def mix(a,b,f):return tuple(np.uint8(np.clip(np.array(a)*(1-f)+np.array(b)*f,0,255)))
def paint_clouds(rgb,x,y,network):
    rng=np.random.default_rng(85302)
    base=network(rng,4,6,x,y)
    lace=network(rng,11,38,x,y)*.52+network(rng,23,77,x,y)*.22+network(rng,61,160,x,y)*.1
    warm=np.exp(-((x-.24)/.49)**2-((y-.75)/.18)**2)
    rgb[:]+=warm[:,:,None]*np.array([3,6,2])
    # Filaments flare where the low western light catches the bottom of each deck.
    for level,span,tilt,phase in [(.125,.037,-.105,1.0),(.24,.019,-.115,3.1),(.45,.025,-.068,.1),(.695,.015,-.043,3.4),(.761,.012,-.032,1.83)]:
        center=level+tilt*(x-.5)+.014*np.sin(x*12+phase)+.015*base
        height=(y-center)/span
        warp=lace*.99+.22*np.sin(25*x+phase)
        veil=np.clip(1.07-np.abs(height-warp),0,1)**.67
        breaks=np.clip(.3+.69*network(rng,5,3,x,y),0,1)
        a=(veil*breaks*.54)[:,:,None]
        shadow=np.array([99+level*118,101+level*72,141+level*26])
        rgb[:]=rgb*(1-a)+shadow*a
        lit=np.exp(-((height-warp-.55)/.23)**2)*breaks*np.clip(.63+.40*lace,0,1)
        a=(lit*.55)[:,:,None]
        rgb[:]=rgb*(1-a)+np.array([234+level*12,164+level*27,157+level*8])*a
    veil=(network(rng,14,21,x,y)*1.28+network(rng,45,89,x,y)*.64)
    rgb[:]+=veil[:,:,None]

def paint_town(im):
    w,h=im.size; rng=np.random.default_rng(97406); d=ImageDraw.Draw(im)
    def p(x,y):return x*w,y*h
    def poly(pts,col):d.polygon([p(*v) for v in pts],fill=col)
    def line(pts,col,width):
        d.line([p(*q) for q in pts],fill=col,width=max(1,int(width*w)))
    # The last light is still strong enough to separate the hills and river terraces.
    for k,(level,col) in enumerate([(.837,(202,163,158)),(.858,(180,147,151))]):
        xx=np.linspace(-.02,1.02,140)
        sy=level+.009*np.sin(16*xx+k*2)+.008*np.sin(32*xx+1.4)+.015*np.cos(8*xx-.2*k)
        poly([(-.02,1.1)]+list(zip(xx,sy))+[(1.02,1.1)],col)
    layers=[
        (.865,.009,.021,(167,142,150),(182,151,151),(155,134,146)),
        (.902,.015,.034,(144,125,142),(161,136,146),(131,117,138)),
        (.958,.026,.049,(116,106,130),(135,115,133),(101,96,123)),
        (1.042,.047,.088,(80,82,111),(105,95,117),(65,72,101))]
    for k,(level,lo,hi,wall,roof,side) in enumerate(layers):
        xx=-.06
        while xx<1.03:
            bw=rng.uniform(lo,hi)
            y=level+.011*np.sin(13*xx+1.4*k)+.016*np.cos(8.1*xx-1.35*k)+rng.uniform(-.009,.009)
            rise=rng.uniform(.15,.57)*bw*16/9
            dx=bw*rng.uniform(.12,.29); ridge=rng.uniform(.19,.47)*bw
            tint=rng.uniform(-.09,.12); wallc=mix(wall,(216,164,145),tint); roofc=mix(roof,(222,170,151),tint)
            sidec=mix(side,(188,146,134),tint)
            # Near gables, hipped roofs, occasional flat factories and dormered terraces.
            kind=rng.choice([0,1,2,3],p=[.38,.33,.12,.17]);back=y-.003-.035*bw
            if kind==2:
                poly([(xx,y),(xx+bw,back),(xx+bw,1.13),(xx,1.13)],wallc)
                poly([(xx,y),(xx,back-.003),(xx+bw,back-.005),(xx+bw,back)],roofc)
            else:
                poly([(xx,y),(xx+bw,back),(xx+bw,1.13),(xx,1.13)],wallc)
                poly([(xx,y),(xx+dx,back+.002),(xx+dx,1.13),(xx,1.13)],sidec)
                ridge_x=xx+ridge
                left_pitch=[(xx-.002,y),(ridge_x,y-rise),(xx+dx,back+.002)]
                far_pitch=[(ridge_x,y-rise),(xx+bw-(dx if kind==1 else ridge*.28),back-rise),(xx+bw+.001,back),(xx+dx,back+.002)]
                poly(left_pitch,mix(sidec,roofc,.3));poly(far_pitch,roofc)
                if k>=2:
                    line([(ridge_x,y-rise),(xx+bw-dx,back-rise)],mix(roofc,(211,156,140),.20),.00029)
                if k>=2 and kind==3:
                    for f in (.4,.69):
                        xr=xx+bw*f; yy=back-rise*.39
                        poly([(xr-bw*.055,yy),(xr-bw*.055,yy-rise*.32),(xr,yy-rise*.44),(xr+bw*.065,yy-rise*.27),(xr+bw*.065,yy)],sidec)
                        line([(xr-bw*.066,yy-rise*.31),(xr,yy-rise*.46),(xr+bw*.08,yy-rise*.27)],mix(roofc,wallc,.24),.0004)
                        poly([(xr-.016*bw,yy-.16*rise),(xr+.025*bw,yy-.17*rise),(xr+.025*bw,yy-.04*rise),(xr-.016*bw,yy-.03*rise)],mix(sidec,(235,163,114),.35))
                if rng.random()<.57:
                    u=xx+rng.uniform(.52,.74)*bw;z=back-rise*.90;cw=bw*rng.uniform(.032,.075);ch=rise*rng.uniform(.25,.68)+.001
                    poly([(u,z+.001),(u,z-ch),(u+cw,z-ch),(u+cw,z+.001)],sidec)
                    line([(u-cw*.12,z-ch),(u+cw*1.12,z-ch)],roofc,.00038)
            if k>=1:
                cols=rng.integers(2,5)
                for rr in range(2):
                    for cc in range(cols):
                        if rng.random()>.71:continue
                        wx=xx+dx+(cc+.48)*(bw-dx)/cols;wy=back+bw*(.26+rr*.48)
                        wc=mix(sidec,(243,181,129),rng.uniform(.36,.67)) if rng.random()<.30 else mix(sidec,wallc,.17)
                        poly([(wx,wy),(wx+bw*.047,wy-.0004),(wx+bw*.046,wy+bw*.095),(wx,wy+bw*.095)],wc)
            xx+=bw*rng.uniform(.85,1.025)
