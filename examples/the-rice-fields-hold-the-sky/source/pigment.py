"""Angular sky and ridge washes. The same painted sky is sampled by reflected rays."""
import cv2
import numpy as np
from spatial import smooth
cv2.setNumThreads(1)
def mix(a,b,t):
    if isinstance(t,np.ndarray) and t.ndim==2:t=t[...,None]
    return a+(b-a)*t
def rgb(v):return np.asarray(v,dtype='f')
def nfield(shape,cellx,celly,seed):
    h,w=shape
    rng=np.random.default_rng(int(seed))
    low=rng.uniform(-1,1,(max(3,round(h/celly)+2),max(3,round(w/cellx)+2))).astype('f')
    return cv2.resize(low,(w,h),interpolation=cv2.INTER_CUBIC)

def pigment_noise(shape,scale,seed):
    return (.52*nfield(shape,scale,scale*.64,seed)+.28*nfield(shape,scale*.37,scale*.30,seed+1)+
            .14*nfield(shape,scale*.10,scale*.09,seed+2)+.06*nfield(shape,scale*.031,scale*.027,seed+3))

def damp_join(under,over,wet):
    # Two mobile loads on one wet region of the paper. The dry ends lock the edge.
    amounts=np.stack([under,over],axis=-1).astype('f')
    for _ in range(16):
        flow=np.zeros_like(amounts)
        for axis in [0,1]:
            a=np.roll(amounts,-1,axis)
            w=np.minimum(wet,np.roll(wet,-1,axis))
            transfer=(a-amounts)*(w*(.19 if axis==0 else .13))[...,None]
            flow+=transfer-np.roll(transfer,1,axis)
        amounts+=flow
    return amounts[...,0],amounts[...,1]

def hills_profile(a,heights,noise):
    angles=np.linspace(-.84,.84,len(heights))
    base=np.interp(a,angles,heights)
    return base + .0062*np.sin(27*a+noise)+.0034*np.sin(57*a+.8*noise)+.0018*np.sin(124*a-noise)+.00065*np.sin(267*a)+.00043*np.sin(524*a+noise)

def make_environment(p):
    w,h=2140,880
    a,e=np.meshgrid(np.linspace(-.84,.84,w,dtype='f'),np.linspace(.70,-.09,h,dtype='f'))
    s=p['seed']; pal=p['palette'];shape=(h,w)
    n=pigment_noise(shape,170,s+12)
    medium=nfield(shape,27,21,s+25)
    speck=nfield(shape,3,3,s+33)
    glow=np.exp(-((a-.18)/.34)**2)
    t=smooth((e-.015)/.43)
    image=mix(rgb(pal['paper']),rgb(pal['sky_blue']),t)
    image=mix(image,rgb(pal['dawn']),np.exp(-((e-.076)/.186)**2)*(.19+.66*glow))
    image=mix(image,rgb([215,173,159]),np.exp(-((e-.145)/.058)**2)*(.08+.17*(1-glow)))
    # Broad ragged cloud sheets. The wet edge has a tide mark where a sheet
    # thins, a softer luminous side, and a few colder granulating underbellies.
    for i,(height,thick,phase) in enumerate([(.119,.015,1.1),(.225,.037,-.3),(.383,.044,2.9),(.525,.075,-1.9)]):
        spine=height+.021*np.sin(a*7.1+phase)+.012*np.cos(a*14.3-.8*i)
        va=(e-spine)/thick + n*1.85 + medium*.12
        breakup=.52+.43*np.sin(a*(6.8+i*1.5)+phase*2)+.46*n
        coverage=smooth((1-np.abs(va))/.72)*smooth((breakup+.16)*1.6)
        shadow=smooth((.26-va)*.83)*(.56+.33*n)
        color=mix(rgb([245,207,180]),rgb(pal['cloud_shadow']),shadow)
        amt=coverage*(.35+.24*smooth((e-.16)/.19))
        image=mix(image,color,amt)
        rim=np.exp(-((va+.78)/.14)**2)*smooth(breakup*1.8)*.050
        image=mix(image,rgb([155,128,145]),rim)
    image+= (n*6.8+medium*1.2+speck*.92)[...,None]
    # Build isolated wet and dry passages along the flanks of the ranges.
    peaks=[
      [.069,.093,.107,.098,.075,.055,.071,.101,.113,.079,.065,.089,.068,.096,.079,.07,.09],
      [.060,.084,.067,.081,.060,.035,.041,.054,.078,.064,.042,.061,.058,.057,.07,.05,.04],
      [.074,.096,.117,.087,.094,.073,.043,.008,.006,.022,.035,.061,.073,.056,.072,.094,.108],
      [.025,.054,.052,.067,.044,.041,.014,-.007,-.017,-.009,.004,.024,.051,.062,.047,.063,.082]]
    colors=[pal['far_ridge'],[128,145,157],[97,129,137],pal['forest']]
    for i,pts in enumerate(peaks):
        edge=hills_profile(a,pts,i*1.71)+.0013*medium+.0005*speck
        below=(edge-e)
        dry=smooth((below+.0006)/(.0017 if i<2 else .0012))
        # Ragged descending shoulders and broad, partly reserved light planes.
        folded=np.sin(48*a+e*81+i*2.1+1.2*np.sin(11*a))+n*.83
        flank=smooth((folded+.38)*.85)
        pale=rgb([229,214,196]) if i<2 else rgb([194,192,164])
        col=mix(rgb(colors[i]),pale,.19*flank+.095*(n+.8)+.13*glow)
        col+=(n*9+medium*2.6+speck*1.8)[...,None]
        fogline=.018+.014*np.sin(5.6*a+i*.69)+.005*np.cos(a*30+i)+n*.010
        lift=np.exp(-((e-fogline)/(.024+.003*i))**2)
        opacity=dry*((.62+.085*i)-lift*(.44+.10*i)*p['mist_density'])*(.96-.16*glow)
        image=mix(image,col,opacity.clip(0,.95))
        # Mist at the base is mingled into the previous pigment; exposed crests
        # remain dry. Use a reduced physical paper grid for capillary spread.
        moisture=np.exp(-((e-fogline)/.018)**2)*smooth((n+.65)*1.12)
        bloom=smooth((lift-.4)/.55)*(.11+.16*glow)*p['mist_density']
        dw,dh=w//3,h//3
        small=lambda v:cv2.resize(v,(dw,dh),interpolation=cv2.INTER_AREA)
        d,m=damp_join(small(opacity),small(bloom),small(moisture))
        dwash=cv2.resize(d,(w,h),interpolation=cv2.INTER_LINEAR)-opacity
        image=mix(image,col,(dwash*moisture*.7).clip(-.2,.2))
        image=mix(image,rgb([240,228,209]),cv2.resize(m,(w,h))* (1-.5*dry*(1-moisture)))
    return np.float32(np.clip(image,0,255))
def sky_sample(texture,a,e):
    x=((a+.84)/1.68*(texture.shape[1]-1)).astype('f')
    y=((.70-e)/.79*(texture.shape[0]-1)).astype('f')
    return cv2.remap(texture,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
