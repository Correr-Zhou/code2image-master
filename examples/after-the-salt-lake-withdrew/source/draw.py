"""Salt pan. Generate a feed/removal landscape, evolve a Gray–Scott field, and depict its final frame."""
import argparse
import ctypes
import json
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

HERE = Path(__file__).resolve().parent
F32 = np.float32

def smooth(a, b, x):
    t = np.clip((x-a)/(b-a), 0., 1.)
    return t*t*(3-2*t)

def resize(values, wh):
    return np.array(Image.fromarray(values.astype('float32')).resize(wh, Image.Resampling.BICUBIC))

def noise(shape, cells, rng):
    return resize(rng.normal(0, 1, (cells[1], cells[0])).astype('float32'), shape)

def domain(p):
    w,h = p['grid']
    x,y = np.meshgrid(np.linspace(0,1,w,dtype=F32), np.linspace(0,1,h,dtype=F32))
    rng = np.random.default_rng(p['domain_seed'])
    jitter = (0.035*noise((w,h),(9,7),rng)+0.011*noise((w,h),(24,15),rng)
              +0.0038*noise((w,h),(58,31),rng)+0.0016*noise((w,h),(138,76),rng))
    # The northern bank is active. A lower, gentler shelf turns the other bank to salt.
    center=.73-.48*x-.13*np.sin(6.2*x)+.055*np.sin(12*x+.2)
    width=.11+.43*np.exp(-((x+.005)/.20)**2)+.105*np.exp(-((x-.89)/.21)**2)
    north=3.45*(center-y)
    south=(y-center-width)*3.6
    d=np.maximum(north,south)
    d+=.135*np.exp(-((x-.49)/.16)**2-((y-.58)/.11)**2)
    d-=.10*np.exp(-((x-.72)/.11)**2-((y-.40)/.10)**2)
    return d+jitter*1.13, x, y

def run_field(p, d, x, y):
    rng = np.random.default_rng(p['seed'])
    w,h = p['grid']
    center=.73-.48*x-.13*np.sin(6.2*x)+.055*np.sin(12*x+.2)
    upper=1-smooth(-.01,.09,y-center)
    period=.130+.062*np.exp(-((x-.28)/.10)**2)+.036*np.exp(-((x-.62)/.13)**2)
    activity=np.exp(-((d-.025)/period)**4)*upper
    # Suppressed background growth lets outlying mineral nuclei remain irregular and dispersed.
    f=(p['feed_dry']*(1-activity)+p['feed_margin']*activity).astype(F32)
    k=(p['kill_dry']*(1-activity)+p['kill_margin']*activity).astype(F32)
    u=np.ones((h,w),F32)
    v=np.zeros_like(u)
    # Seed short differently oriented activator slivers around the evaporating band.
    n=int(w*h*.005)
    for _ in range(n):
        col,row=rng.integers(0,w),rng.integers(0,h)
        if rng.random()>.84*activity[row,col]: continue
        length,width = rng.uniform(2.5,7.),rng.uniform(1.3,3.2)
        theta=rng.uniform(-np.pi,np.pi)
        rx=int(length+2)
        sl=np.s_[max(0,row-rx):min(h,row+rx+1),max(0,col-rx):min(w,col+rx+1)]
        yy,xx=np.mgrid[sl]
        dx=(xx-col)*np.cos(theta)+(yy-row)*np.sin(theta)
        dy=-(xx-col)*np.sin(theta)+(yy-row)*np.cos(theta)
        mask=(dx/length)**2+(dy/width)**2 < 1
        u[sl][mask]=.42
        v[sl][mask]=rng.uniform(.45,.64)
    # Dry nuclei occur in widely separated families. Most of the white pan is undisturbed.
    # Exposed nuclei precipitate at unequal times. Stagger the dry slivers, holding the
    # established margin and its original day-zero seeds fixed.
    dry_events={t:[] for t in p['dry_birth_steps']}
    dry_rng=np.random.default_rng(p['dry_seed'])
    def plant_dry(col,row):
        birth=int(dry_rng.choice(p['dry_birth_steps']))
        angle=dry_rng.normal(-.26,.68)
        length=dry_rng.uniform(4.,14.)
        width=dry_rng.uniform(1.8,3.6)
        skew=dry_rng.uniform(-.6,.7)
        dry_events[birth].append((col,row,angle,length,width,skew))
    def apply_slivers(events):
        for col,row,theta,length,width,skew in events:
            span=int(length+5)
            sl=np.s_[max(0,row-span):min(h,row+span+1),max(0,col-span):min(w,col+span+1)]
            yy,xx=np.mgrid[sl]
            xx,yy=xx-col,yy-row
            along=(xx*np.cos(theta)+yy*np.sin(theta))/length
            across=(-xx*np.sin(theta)+yy*np.cos(theta))/width
            shape=along**2+((across-skew*(along**2+.6*along))/(1.+.24*along))**2<1
            u[sl][shape]=.41
            v[sl][shape]=.55
    # Eroded connected runnels fan north: the interruptions increase toward the dry tips.
    for cx, extent, direction in [(.13,.19,-.35),(.24,.16,.25),(.39,.25,-.31),
                                 (.59,.18,.44),(.78,.22,-.3),(.91,.10,.44)]:
        base=.73-.48*cx-.13*np.sin(6.2*cx)+.055*np.sin(12*cx+.2)
        for t in np.linspace(0,1,25):
            if rng.random()<.14+.69*t: continue
            px=cx+extent*direction*t+.010*np.sin(9*t+cx*7)+rng.normal(0,.004+.008*t)
            py=base-extent*t+rng.normal(0,.004+.009*t)
            col,row=int(px*w),int(py*h)
            if not(6<col<w-6 and 6<row<h-6):continue
            sz=int(rng.integers(2,5))
            if d[row,col]>.20: plant_dry(col,row)
            else:
                u[row-sz:row+sz,col-sz:col+sz]=.43
                v[row-sz:row+sz,col-sz:col+sz]=.53
    for cx,cy,count in [(.095,.38,3),(.225,.20,2),(.36,.30,5),(.52,.26,1),(.76,.16,2),(.281,.806,1)]:
        for _ in range(count):
            col=int((cx+rng.normal(0,.031))*w); row=int((cy+rng.normal(0,.023))*h)
            sz=int(rng.integers(2,5))
            if 6<col<w-6 and 6<row<h-6 and d[row,col]>.18:
                plant_dry(col,row)
    with tempfile.TemporaryDirectory() as tmp:
        lib=Path(tmp)/'solver.so'
        subprocess.run(['cc','-O3','-std=c99','-fPIC','-shared','-ffp-contract=off',
                        str(HERE/'gray_scott.c'),'-o',str(lib)],check=True)
        solve=ctypes.CDLL(str(lib)).evolve
        plane=np.ctypeslib.ndpointer(dtype=F32,ndim=2,flags='C_CONTIGUOUS')
        solve.argtypes=[plane]*6+[ctypes.c_int]*3+[ctypes.c_float]*3
        solve.restype=None
        un,vn=np.empty_like(u),np.empty_like(v)
        # A dry substrate gradient interrupts local ring symmetry before colonies can close.
        substrate=noise((w,h),(113,65),dry_rng)
        k+=smooth(.18,.33,d)*np.tanh(substrate)*.0044
        previous=0
        for end in sorted(set(dry_events)|{p['steps']}):
            if not 0<=end<=p['steps']: continue
            solve(u,v,un,vn,f,k,w,h,end-previous,p['Du'],p['Dv'],p['dt'])
            apply_slivers(dry_events.get(end,[]))
            previous=end
    return u,v

def blend(rgb, color, alpha):
    return rgb + (np.array(color,dtype=F32)-rgb)*alpha[...,None]

def paint(p, d, u, v, size, formal):
    w,h=size
    rng=np.random.default_rng(p['surface_seed'])
    apron=resize(gaussian_filter(v,(7.0,9.0)),size) if formal else None
    d,u,v=(resize(a,size) for a in (d,u,v))
    broad=noise(size,(8,6),rng)
    fleck=noise(size,(92,54),rng)
    bed=noise(size,(39,24),rng)
    pal=p['palette']
    # Brine depth is a relative level in the same field that controls nucleation.
    stops=[(-1.3,'brine'),(-.65,'brine'),(-.33,'water'),(-.16,'shoal'),(-.02,'mud'),
           (.09,'oxide'),(.17,'aged_salt'),(.27,'gypsum'),(.49,'chalk'),(3.,'chalk')]
    rgb=np.stack([np.interp(d,[e[0] for e in stops],[pal[k][i] for _,k in stops]) for i in range(3)],axis=-1).astype(F32)
    # Salt leaches unevenly over the shallow, passive lower shelf.
    yy,xx=np.ogrid[0:1:complex(h),0:1:complex(w)]
    c=.73-.48*xx-.13*np.sin(6.2*xx)+.055*np.sin(12*xx+.2)
    lower=smooth(.025,.10,yy-c).astype(F32)
    faded=lower*np.exp(-((d-.09)/.13)**2)*(.42+.44*smooth(-.85,.70,bed+broad*.58))
    rgb=blend(rgb,[223,204,165],faded)
    rgb += (broad*2.4+bed*1.5+fleck*.6)[...,None]
    low=1-u
    # Diffused salt haloes and rings use the same activator/depletion boundaries.
    halo=smooth(.043,.25,low)*(1-smooth(.29,.62,low))
    rgb=blend(rgb,pal['chalk'],halo*.58)
    core=smooth(.075,.34,v)
    wet=1-smooth(-.03,.30,d)
    ink=np.array([126.,83.,57.])+wet[...,None]*np.array([-88.,-4.,16.])
    rgb=blend(rgb,ink,core*(.29+.61*wet)*(.77+.22*smooth(-.9,.85,bed)))
    heart=smooth(.28,.405,v)
    rgb=blend(rgb,pal['ridge'],heart*(.30+.21*wet))
    # Uneven old strandlines only occur in the exposed band. Each has its own interval.
    for level,width,strength in [(.125,.012,.45),(.215,.013,.56),(.27,.009,.36),(.39,.015,.26),(.46,.009,.28),(.69,.017,.15)]:
        rib=np.exp(-((d-level)/width)**2)*smooth(-1.25,.68,bed+broad*.42)
        rgb=blend(rgb,pal['chalk'],rib*strength)
    if formal:
        from surface import deposit
        rgb=deposit(rgb,d,low,v,apron,wet,bed,broad,size,rng,noise,resize,smooth,blend)
    return Image.fromarray(np.uint8(np.clip(rgb+.5,0,255)))

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--parameters',type=Path,default=HERE/'parameters.json')
    a.add_argument('--output',type=Path,default=Path('final.png'))
    a.add_argument('--study',action='store_true')
    a.add_argument('--field',type=Path,help='optional compressed archive of both terminal concentrations and the domain')
    a.add_argument('--from-field',type=Path,help='repaint editable terminal U, V and domain arrays without evolving the PDE')
    args=a.parse_args()
    p=json.loads(args.parameters.read_text())
    if args.from_field:
        with np.load(args.from_field) as archive:
            u,v,d=(archive[key] for key in ('U','V','domain'))
        shape=(p['grid'][1],p['grid'][0])
        if any(a.shape != shape for a in (u,v,d)):
            a.error("field dimensions disagree with grid in parameters")
    else:
        d,x,y=domain(p)
        u,v=run_field(p,d,x,y)
    if args.field: np.savez_compressed(args.field,U=u,V=v,domain=d)
    paint(p,d,u,v,(768,432) if args.study else tuple(p['canvas']),not args.study).save(args.output)
if __name__=='__main__':
    main()
