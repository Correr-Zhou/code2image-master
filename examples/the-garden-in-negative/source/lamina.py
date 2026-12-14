"""Tissue transmittance and the dichotomous venation of individual blades."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter


def noise_field(rng, size, lattice):
    """Bicubic, zero-centered random field at a specified grain size."""
    w,h=size
    low=rng.normal(0,1,(max(2,lattice[1]),max(2,lattice[0]))).astype('float32')
    return np.asarray(Image.fromarray(low).resize((w,h),Image.Resampling.BICUBIC))


def vein_map(leaf, size):
    w,h=size
    rng=np.random.default_rng(4000+leaf['seed'])
    # Draw bifurcations in the leaf's angular / radial chart. Constrained
    # descendant intervals keep the strands open without cross connections.
    channels=[Image.new('L',size),Image.new('L',size)]
    draws=[ImageDraw.Draw(ch) for ch in channels]
    for_root=int(7+round(leaf['length']/35))
    divs=np.linspace(-1,1,for_root+1)
    divs[1:-1]+=rng.uniform(-.035,.035,for_root-1)
    def grow(lo,hi,start_u,start_r,end_r,depth,strength):
        tip_u=(lo+hi)*.5+rng.uniform(-.16,.16)*(hi-lo)
        n=32
        t=np.linspace(0,1,n)
        rad=start_r+(end_r-start_r)*t
        # The tangent eases away from the parent's trajectory at the fork.
        angular=start_u+(tip_u-start_u)*(t*(.45+.55*t))
        angular+=rng.uniform(-.09,.09)*(hi-lo)*np.sin(np.pi*t)
        angular+=.007*np.sin(rad*5+leaf['seed']*.5)*(1-abs(angular))
        points=np.column_stack([(angular+1)*(w-1)*.5,rad*(h-1)])
        for i in range(n-1):
            physical_w=(.21+.12*(3-depth))*(1.23-.37*rad[i])*strength
            localw=physical_w*w/(max(.10,rad[i])*leaf['length']*np.deg2rad(leaf['span']))
            a,b=points[i:i+2]
            draws[0].line([tuple(a),tuple(b)],fill=int(137+91*strength/1.35),width=max(1,round(localw)))
            offset=1.3*max(1,localw)
            draws[1].line([tuple(a+[offset,0]),tuple(b+[offset,0])],fill=150,width=max(1,round(localw*.7)))
        if depth>=3 or end_r>=.997:return
        split=(lo+hi)/2+rng.uniform(-.12,.12)*(hi-lo)
        children=[(lo,split),(split,hi)]
        for a,b in children:
            e=1 if depth>=2 else min(1,end_r+rng.uniform(.16,.38))
            grow(a,b,tip_u,end_r,e,depth+1,rng.uniform(.59,1.25))
    for l,r in zip(divs[:-1],divs[1:]):
        grow(l,r,(l+r)*.5,0,rng.uniform(.08,.25),0,rng.uniform(.79,1.27))
    bright,dark=[gaussian_filter(np.asarray(i,dtype='float32')/255,.66) for i in channels]
    return bright,dark


def tissue(leaf, vein_strength):
    w,h=1401,641
    rng=np.random.default_rng(leaf['seed']+142)
    u=np.linspace(-1,1,w,dtype='float32')[None,:]
    r=np.linspace(0,1,h,dtype='float32')[:,None]
    k=leaf['seed']
    # Thin and dense tissue follow gently wandering ray families. Broader
    # pleats appear at sheet scale, branching bundles resolve at close range.
    ray=u+.038*np.sin(3*r+u*4+k*.32)*r
    coarse=noise_field(rng,(w,h),(19,11))
    fine=noise_field(rng,(w,h),(114,69))
    long_fibres=noise_field(rng,(w,h),(420,30))
    fluting=.135*np.sin(ray*(16+.7*np.sin(k))+k+1.4*np.sin(4*ray+k*.1))
    fluting+=.067*np.sin(ray*37+k*.71+r*1.8)+.043*np.sin(ray*84+r*3.2+k*.4)
    thickness=.87+.14*r+.15*u*np.cos(k)+.10*np.sin(3.5*u+k)+fluting
    thickness+=.059*coarse+.035*fine+.023*long_fibres
    # Perimetric tissue, an uneven capillary line and scattered translucent
    # scars: reserve the interrupted edge detail for blades that have aged.
    rim=np.exp(-((1-r)/.012)**2)
    thickness+=.13*rim*(.7+.4*np.sin(u*36+k))
    vein,dark=vein_map(leaf,(w,h))
    density=-np.log(leaf['trans'])*thickness
    density+=vein_strength*(1.05*vein+.50*gaussian_filter(vein,(1.2,2))-.26*dark)
    density+=.06*np.sin(ray*270+4*r+k)*np.minimum(1,2*r)
    if leaf.get('torn') or k in (32,202,85,84):
        center=rng.choice([-.78,.67])
        for _ in range(30 if leaf.get('torn') else 13):
            uc=center+rng.normal(0,.135)
            rc=rng.uniform(.61,.97)
            a=rng.uniform(.002,.02);b=rng.uniform(.004,.025)
            x=(u-uc)/a;y=(r-rc)/b
            d=x*x+y*y
            density+=.17*np.exp(-((d-1)/.85)**2)-rng.uniform(.18,.96)*np.exp(-d*1.5)
    return np.maximum(density,.07).astype('float32')
