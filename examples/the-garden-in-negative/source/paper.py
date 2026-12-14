"""Hand-coated sensitizer, local water marks, paper fibres and development."""
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from lamina import noise_field


def smoothstep(a,b,x):
    v=np.clip((x-a)/(b-a),0,1)
    return v*v*(3-2*v)


def rain_masks(size,scale,rng):
    w,h=size
    film=np.zeros((h,w),np.float32)
    # Small capillary imprints from a few wet contacts. Most water stays in
    # irregular groups near a leaf; a displaced bead leaves a thin tide mark.
    pools=[
        (154,385,5.1,.62,-.25,.22),(164.5,381,1.61,.82,0,.26),
        (244,413,6.5,.81,.42,.14),(252,419,1.6,.87,0,.18),
        (306,288,7.4,.67,-.44,.25),(311,297,2.8,.8,0,.24),
        (364,310,3.7,.65,.4,.18),(357,315,1.2,1,0,.25),
        (466,213,4.0,.91,.6,.22),(470,202,1.8,.8,0,.17),
        (502,328,8.9,.59,.73,.17),(512,332,3.2,.9,0,.13),
        (558,405,3.6,.62,.62,.25),(630,359,6.8,.78,-.29,.22),
        (705,282,5.5,.68,.2,.16),(713,287,1.7,.8,0,.24),
        (770,251,2.9,.84,.1,.20),(827,201,3.4,.78,.57,.18)]
    for j,(cx,cy,rad,squash,turn,amount) in enumerate(pools):
        margin=int(rad*scale*1.6+5);x0=int(cx*scale);y0=int(cy*scale)
        sy=slice(y0-margin,y0+margin+1);sx=slice(x0-margin,x0+margin+1)
        y,x=np.mgrid[-margin:margin+1,-margin:margin+1].astype('float32')/(scale*rad)
        xx=x*np.cos(turn)+y*np.sin(turn);yy=(-x*np.sin(turn)+y*np.cos(turn))/squash
        angle=np.arctan2(yy,xx);dist=np.hypot(xx,yy)
        phase=rng.uniform(0,6.28)
        # A wet sheet wicks preferentially along the grain. In some marks only
        # a retreating mineral rim survives; others retain a broken wet core.
        paper_wick=.043*np.sin(7*xx+2*yy+phase)*np.cos(9*yy-xx)
        paper_wick+=.024*np.cos(18*xx+yy+2*phase)*np.sin(15*yy+xx)
        boundary=1+.09*np.sin(3*angle+phase)+.053*np.cos(5*angle-phase)+paper_wick
        d=dist-boundary
        sector=.5+.5*np.cos(angle-phase)
        feather=.045+.17*(1-sector)+.035*np.sin(3*angle+phase)**2
        inside=1-smoothstep(-feather,feather,d)
        wet=.54+.46*np.sin(5*xx+2*yy-phase+1.9*np.sin(3*yy))
        tide=np.exp(-((d+.07)/(feather*.65+.028))**2)
        segment=smoothstep(-.47,.67,np.cos(angle-phase)+.50*np.sin(3*angle+phase))
        inner=(.06+.19*wet+.24*sector)*(1+.36*np.sin(4*yy+xx))
        receding=.30*np.exp(-((d+.33+.06*np.sin(4*angle))/(.065+.09*wet))**2)*segment
        bloom=inside*inner+tide*segment*(.46+.48*wet)+receding
        bloom-=.13*segment*np.exp(-((d-.085)/.14)**2)
        if j in (0,4,10,13):
            # A wiped passage and a pale remnant at its tip link residual
            # water to the specimen handling, with a soft interruption.
            drag=np.exp(-((xx-.83)/.42)**2-((yy-.13-.2*xx)/.22)**2)
            bloom+=.23*drag
        film[sy,sx]+=amount*1.28*bloom
    return film


def fibre_field(rng,wh,scale):
    w,h=wh
    fibres=Image.new('L',wh,128);draw=ImageDraw.Draw(fibres)
    for _ in range(int(12500*w*h/(2560*1440))):
        x=rng.uniform(0,w);y=rng.uniform(0,h)
        length=rng.gamma(1.6,1.33)*scale+.45
        a=rng.uniform(0,6.283)
        dx,dy=np.cos(a)*length,np.sin(a)*length
        bow=rng.uniform(-.23,.23)
        draw.line([(x,y),(x+.52*dx-bow*dy,y+.52*dy+bow*dx),(x+dx,y+dy)],
                  fill=int(rng.uniform(65,193)),width=1)
    return (np.asarray(fibres,dtype='float32')-128)/80


def develop(scene,expo,scale):
    h,w=expo.shape;size=(w,h)
    rng=np.random.default_rng(scene['seed'])
    def noise(nx,ny):return noise_field(rng,size,(nx,ny))
    # Use sheet coordinates for the irregular passage of a flat sizing brush.
    x=np.arange(w,dtype='float32')[None,:]/scale
    y=np.arange(h,dtype='float32')[:,None]/scale
    l,t,r,b=scene['field']
    broad=noise(9,5);cloud=noise(43,26); fine=noise(266,152)
    little=noise(570,320)
    row=noise_field(rng,(1,h),(2,125))
    col=noise_field(rng,(w,1),(186,2))
    left=l+3.4*np.sin(y*.043)+1.9*np.sin(y*.139)+1.8*row
    right=r+3.7*np.sin(y*.034+.7)+1.35*np.sin(y*.164)+1.9*row
    top=t+2.3*np.sin(x*.013)+1.3*np.sin(x*.046+.6)+.84*col
    bottom=b+2.2*np.sin(x*.016+.35)+1.13*np.sin(x*.058)+.68*col
    # The tips drag horizontally and skip on the tooth at the far edge. An
    # irregular second pass at top and foot changes the blue before drying.
    hairs=rng.normal(0,1,(h,1)).astype('float32')
    warp=fine*.48+.73*little
    side_dist=np.minimum(x-left,right-x)
    side=side_dist+1.8*hairs+warp
    vertical=np.minimum(y-top,bottom-y)
    edge=np.minimum(side,vertical+.57*fine)
    coating=smoothstep(-1.6,2.8,edge)
    fringe=np.exp(-(np.maximum(0,-side_dist)/4)**1.35)*(side_dist<2)
    coating=np.maximum(coating,.49*fringe*smoothstep(.45,1.9,hairs+.3*fine)*smoothstep(-.5,1.,vertical))
    # Dry bristles leave field-aligned parallel streaks in the selvedge.
    side_fade=np.exp(-np.maximum(0,side_dist)/3.8)
    coating*=1-.68*side_fade*smoothstep(.12,1.8,-hairs+.55*little)
    tooth=np.clip(rng.normal(0,1,(h,w)).astype('float32'),-3.2,3.2)
    coating=np.clip(coating+np.exp(-np.abs(edge)/5)*(.065*tooth+.09*fine),0,1)
    near_edge=np.exp(-np.maximum(edge,0)/6.2)
    damp=rain_masks(size,scale,rng)
    f=fibre_field(rng,size,scale)
    # Pigment load lies in broad overlapping brush passages and short fibres.
    bands=.55*np.sin(y*.031+1.22*np.sin(x*.008)+.35*cloud)+.21*np.cos(y*.110+.49*np.sin(x*.017))
    load=scene['coating_strength']+.024*broad+.022*cloud+.015*fine+.010*little+.019*bands
    load-=.078*near_edge+.12*np.exp(-np.maximum(side_dist,0)/12)*np.maximum(0,-row)
    load+=.012*tooth+.012*f
    chem=np.clip(expo*(1-np.clip(damp,-.12,.42))*load,0,1.16)
    # Iron-blue tone curve. Its near-white shoulder keeps opaque stems luminous
    # while the middle of the curve separates one layer from a double layer.
    levels=np.array([0,.025,.08,.17,.29,.42,.60,.78,.94,1.06,1.16])
    paper=np.array(scene['paper']); blue=np.array(scene['blue'])
    palette=np.array([paper,[236,239,228],[214,228,222],[173,207,214],
         [126,176,203],[86,145,186],[45,111,161],[25,81,132],blue+np.array([4,10,13]),blue,blue-np.array([4,10,12])])
    # Fine colloidal and laid fibre variation stays visible in light tissue too.
    grain=(1.36*tooth+.94*fine+.61*little+1.38*f+.53*cloud)
    rgb=np.empty((h,w,3),dtype='uint8')
    for c in range(3):
        color=np.interp(chem,levels,palette[:,c])
        rgb[...,c]=np.clip(paper[c]+(color-paper[c])*coating+grain,0,255).astype('uint8')
    return Image.fromarray(rgb)
