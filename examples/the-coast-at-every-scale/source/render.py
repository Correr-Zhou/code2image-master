"""Height-field scene, recursive coastline construction and orthographic rendering."""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, map_coordinates
from scipy.interpolate import CubicSpline

def contour(knots, seed, amount):
    # Periodic cubic gives the broad water-turns. Each interval then inherits a
    # bent, off-centre midpoint, with decreasing amplitude and a seeded sign.
    p = np.asarray(knots, dtype=float)
    seg = np.linalg.norm(np.roll(p,-1,axis=0)-p, axis=1)
    u = np.r_[0, np.cumsum(seg)]
    spline = CubicSpline(u, np.vstack([p,p[0]]), bc_type='periodic')
    p = spline(np.arange(0,u[-1],np.clip(np.median(seg)*.4,1.8,19)))
    rng = np.random.default_rng(seed)
    for generation in range(6):
        delta = np.roll(p,-1,axis=0)-p
        normal = np.column_stack([-delta[:,1],delta[:,0]])
        split = rng.uniform(.37,.63,(len(p),1))
        offset = rng.normal(0,amount*.91**generation,(len(p),1))
        q = np.empty((len(p)*2,2))
        q[0::2] = p
        q[1::2] = p + delta*split + normal*offset
        p = q
        if np.median(np.linalg.norm(delta,axis=1))<.85:
            break
    return p

def transform(knots, spec):
    x,y,a,b,angle = spec
    co,si=np.cos(np.deg2rad(angle)),np.sin(np.deg2rad(angle))
    t=np.asarray(knots)*[a,b]
    return t@np.array([[co,si],[-si,co]])+[x,y]

def lattice(x,y,period,seed):
    i=np.floor(x/period).astype(np.int32); j=np.floor(y/period).astype(np.int32)
    f=x/period-i; g=y/period-j
    f=(f*f*(3-2*f)).astype('f'); g=(g*g*(3-2*g)).astype('f')
    def corner(a,b):
        with np.errstate(over='ignore'):
            h=a.astype('uint32')*np.uint32(1597334677) ^ b.astype('uint32')*np.uint32(3812015801) ^ np.uint32(seed*1289)
            h^=h>>np.uint32(16); h*=np.uint32(2246822519); h^=h>>np.uint32(13)
        return (h.astype('f')/np.float32(2147483648)-1)
    return (1-g)*((1-f)*corner(i,j)+f*corner(i+1,j))+g*((1-f)*corner(i,j+1)+f*corner(i+1,j+1))

def mix(a,b,t):
    return np.asarray(a,dtype='f')+(np.asarray(b,dtype='f')-a)*np.clip(t,0,1)[...,None]

def basins(cfg):
    """Expand the normalized translations, scales and rotations of tidal basins."""
    def family(parent, descendants):
        yield parent
        px,py,rx,ry,angle=parent
        ca,sa=np.cos(np.deg2rad(angle)),np.sin(np.deg2rad(angle))
        for node in descendants:
            dx,dy,sx,sy,turn=node['transform']
            child=[px+rx*dx*ca-ry*dy*sa,py+rx*dx*sa+ry*dy*ca,
                   rx*sx,ry*sy,angle+turn]
            yield from family(child,node.get('children',[]))
    for basin in cfg['basin_families']:
        yield from family(basin['root'],basin.get('children',[]))

def scene(step, config):
    cfg=config
    origin=np.array([-650,-560]); box=np.array([2070,1330])
    size=np.ceil((box-origin)/step).astype(int)
    img=Image.new('L',tuple(size))
    pen=ImageDraw.Draw(img)
    seed=cfg.get('seed',421)
    def mark(coords,tone,seq,rough):
        points=contour(coords,seq,rough)
        xy=(points-origin)/step
        pen.polygon([tuple(a) for a in xy],fill=tone)
    mark(cfg['coastline'],255,seed,.21)
    for i,spec in enumerate(basins(cfg)):
        mark(transform(cfg['pool_profile'],spec),0,seed+i+9,.13)
    for i,spec in enumerate(cfg.get('reefs',[])):
        mark(transform(cfg['pool_profile'],spec),255,seed+i+93,.25)
    mask=np.asarray(img)>0
    dist=((distance_transform_edt(mask)-distance_transform_edt(~mask))*step).astype('f')
    Y,X=np.ogrid[:size[1],:size[0]]
    x=(X*step+origin[0]).astype('f'); y=(Y*step+origin[1]).astype('f')
    a=lattice(x,y,110,seed+1); b=lattice(x,y,34,seed+2)
    c=lattice(x,y,12,seed+3)
    phase=.054*x-.094*y + 2.8*a+1.3*b+.35*c
    fold=np.sin(phase)+.36*np.sin(phase*1.83+.7*c)
    d=np.maximum(dist,0)
    h=(1-np.exp(-d/29))*(35+13*a+8*b+5*fold)+.22*np.minimum(d,135)
    h+=np.minimum(d/7,1)*(1.5*c+1.9*fold)
    for bx,by,rx,ry,fraction in cfg.get('low_shelves',[]):
        bowl=np.exp(-((x-bx)/rx)**4-((y-by)/ry)**4)
        h*=1-fraction*bowl
    h=np.maximum(h,0).astype('f')
    gy,gx=np.gradient(h,step)
    ndot=(.70-.62*gx-.36*gy)/np.sqrt(1+gx*gx+gy*gy)
    shadow=np.ones(h.shape,'f')
    for length in [4,9,17,30]:
        dx=int(-.86*length/step); dy=int(-.5*length/step)
        obs=np.roll(h,(-dy,-dx),axis=(0,1))-h-length*.88
        shadow=np.minimum(shadow,1-.40*np.clip(obs/5,0,1))
    light=(.68+.44*np.clip(ndot,0,1))*shadow
    # The signed distance and the shared height displace each exposed rock bed.
    # Quartz ribs, darker silt lenses and the fine bedding all follow that field.
    offshore=np.maximum(0,-dist)
    grain=lattice(x,y,4.0,seed+12)
    salt=lattice(x,y,1.38,seed+19)
    bedding=(.015*x-.025*y + 2.05*np.sin(x/201+y/230)
             +.78*np.sin(x/64-y/127)+1.5*a+.38*b+.12*c
             +.025*h)*cfg['bedding_scale']
    envelope=.5+.5*np.sin(.67*bedding+.6+.34*a)
    ridge=.5+.5*np.sin(3.5*bedding+.42*np.sin(2.1*bedding)+.24*c)
    seamphase=9.5*bedding+.48*np.sin(6*bedding)+.45*c+.13*grain
    laminate=(.5+.5*np.cos(seamphase))**6
    quartz=(.5+.5*np.cos(seamphase*.41+1.14))**14
    cover=np.clip((d-12)/60,0,1)
    exposure=np.clip(.60+.36*b+.23*a+.24*c,0,1)
    rock=mix(np.array(cfg['sandstone']),np.array(cfg['cliff_light']),
             .19+.38*(1-envelope)+.24*ridge+.16*np.minimum(d/26,1))
    oxide=mix(np.array([147,73,62]),np.array([190,104,76]),.5+.45*a)
    rock=mix(rock,oxide,np.clip(.11+.44*envelope+.28*b+.12*cover,0,.82))
    rock=mix(rock,np.array(cfg['shale']),(.10+.31*exposure)*laminate)
    rock=mix(rock,np.array([246,225,177]),quartz*(.20+.49*exposure))
    fineband=(.5+.5*np.sin(seamphase*2.9+.36*grain))**8
    rock+=((fineband-.16)*10*exposure+2.1*grain+.9*salt)[...,None]
    # A low slate sill weathers to a darker bench interleaved with the strata.
    sill=np.clip((.33+.34*np.sin(.80*bedding+1.5)+.25*b+.15*c-.47)*4.2,0,1)
    rock=mix(rock,np.array([108,100,96]),sill*(.12+.32*cover))
    # Narrow fractures cross the bedding in patches rather than repeating over land.
    joint=.046*x+.021*y+1.4*a+.64*b+.18*c+.05*grain
    cuts=(.5+.5*np.cos(joint*3.4))**29
    rock=mix(rock,np.array([74,66,70]),cuts*np.clip((.27*b+.22*c+.16)*2.5,0,.56))
    apron=np.exp(-d/(5.6+1.2*b))
    rock=mix(rock,np.array([112,92,89]),apron*(.58+.17*c))
    rock*=light[...,None]
    # The common shoreline also locates the shallow reef and exposed breakers.
    # A short shallow passage is followed by nearly untouched open sea.
    bathy=(offshore/(25+7*a+4*b)+.09*c+.035*grain)
    farsea=mix(np.array(cfg['sea_deep']),np.array([16,48,61]),(.42+.3*a)*.35)
    sea=mix(farsea,np.array(cfg['sea_shelf']),np.exp(-np.maximum(bathy,0))*(.78+.10*a))
    reef=np.clip(1-offshore/34,0,1)*np.clip((ridge-.53)*1.8,0,1)
    sea=mix(sea,np.array([81,104,101]),reef*(.27+.1*c))
    pool_area=np.zeros(h.shape,'f')
    for bx,by,rx,ry in cfg.get('pool_areas',[]):
        local=np.exp(-((x-bx)/rx)**6-((y-by)/ry)**6)
        pool_area=np.maximum(pool_area,local)
    sea=mix(sea,np.array(cfg['pool_water']),pool_area*(.51+.11*b))
    # Broken salt bleaches the sloping bank on the larger basin's outside bend.
    main_x,main_y=cfg['basin_families'][0]['root'][:2]
    bank=np.exp(-((x-(main_x-19))/61)**4-((y-(main_y-7))/38)**4)
    bank*=np.clip(.57+.28*b+.15*c,0,1)
    lip=np.exp(-((d-2.4-.7*grain)/2.6)**2)*bank
    rock=mix(rock,np.array([227,195,148]),lip*.66)
    shallows=np.exp(-offshore/5.3)*bank
    sea=mix(sea,np.array([146,174,148]),shallows*.74)
    # Broken two- and three-rank crests concentrate against the exposed capes.
    foam=np.zeros_like(h)
    for offset,width,opacity,phase_offset in [(1.7,1.9,.89,.25),(6.7,1.2,.71,1.3),
                                              (15.3,1.25,.57,2.6),(31.,1.3,.41,4.1)]:
        center=offset*(1+.22*b+.12*c)+.58*grain
        crest=np.exp(-((offshore-center)/width)**2)
        openings=np.clip(.45+.35*np.sin(.044*x+.025*y+2.6*a+phase_offset)
                         +.35*c+.21*grain,0,1)
        foam=np.maximum(foam,crest*opacity*openings)
    foam*=1-.88*pool_area
    sea=mix(sea,np.array([225,228,202]),foam)
    sea+=(grain*np.exp(-offshore/35)*2.2)[...,None]
    rgb=np.clip(np.where(mask[...,None],rock,sea),0,255).astype('uint8')
    return h,rgb,dist,origin,step

def project(model,cam,width):
    h,rgb,dist,origin,step=model
    cx,cy,az,alt,span=cam; scale=span/width; height=width*9//16
    th=np.deg2rad(az); el=np.deg2rad(alt)
    right=np.array([np.cos(th),np.sin(th)]); down=np.array([-np.sin(th),np.cos(th)])
    out=np.empty((height,width,3),np.uint8); measures=[0,0,0]
    for j in range(0,height,192):
        v,u=np.ogrid[j:min(j+192,height),:width]
        u=((u+.5-width/2)*scale).astype('f'); v=((v+.5-height/2)*scale/np.sin(el)).astype('f')
        ox=(cx+right[0]*u+down[0]*v-origin[0])/step
        oy=(cy+right[1]*u+down[1]*v-origin[1])/step
        sx=down[0]/(np.tan(el)*step); sy=down[1]/(np.tan(el)*step)
        def sample(arr,z,order=1):
            return map_coordinates(arr,[oy+z*sy,ox+z*sx],order=order,mode='nearest',prefilter=False)
        z=np.zeros(ox.shape,'f')
        # Descend from above every ridge; nearest upper intersection is visible.
        for level in range(92,-1,-4):
            hit=(z==0)&(sample(h,level)>=level)
            z[hit]=level+1
        upper=z+3; lower=np.maximum(z-1,0)
        for _ in range(4):
            mid=(upper+lower)*.5
            above=(sample(h,mid)<mid)
            upper=np.where(above,mid,upper);lower=np.where(above,lower,mid)
        depth=(upper+lower)*.5
        for ch in range(3): out[j:j+len(v),:,ch]=sample(rgb[...,ch],depth)
        dd=sample(dist,depth)
        measures[0]+=int((dd>0).sum());measures[1]+=int((dd<-75).sum());measures[2]+=int(((dd>=-22)&(dd<=14)).sum())
    names=['exposed_rock_pct_frame','quiet_sea_beyond_75_units_pct_frame','intertidal_edge_pct_frame']
    return Image.fromarray(out),{k:round(100*v/(width*height),1) for k,v in zip(names,measures)}


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--params',default=str(Path(__file__).with_name('parameters.json')))
    parser.add_argument('--output',default='rendered.png')
    parser.add_argument('--width',type=int,help='optional 16:9 preview width, multiple of 16')
    args=parser.parse_args()
    cfg=json.loads(Path(args.params).read_text())
    width=args.width or cfg['width']
    if width<=0 or width%16:
        parser.error('width must be a positive multiple of 16')
    model=scene(cfg['world_step'],cfg)
    picture,_=project(model,cfg['camera'],width)
    picture.save(args.output,format='PNG')
