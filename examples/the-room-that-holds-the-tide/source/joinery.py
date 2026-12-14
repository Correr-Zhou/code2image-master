"""Painted timber and block-printed paper. Distances are in metres."""
import math
import numpy as np
from PIL import Image,ImageDraw
from pigment import *

def timber(along,across,seed):
    # Long weathered fibres interrupted by widening flame figures and changes of cut.
    wobble=.010*fbm(along*1.47,across*6.4,seed)+.0023*np.sin(3.6*along+across*6)
    g=across+wobble
    fibre=fbm(along*2.4,g*342,seed+8)
    layers=.5+.5*np.cos(g*365+7*noise(along*.81,across*13,seed+12))
    return (fibre-.49)*15+(noise(along*1.9,g*52,seed+22)-.5)*12+(layers**7-.20)*4
def wallpaper_tile():
    w,h=232,290
    # A hand-cut sea pink sprig: leaning stems and clusters of three pointed calyxes.
    im=Image.new('L',(w,h));d=ImageDraw.Draw(im)
    def path(points,width=2,ink=130):
        d.line([tuple(z) for z in spline(points)],fill=ink,width=width)
    def leaf(x,y,dx,dy,side,width):
        tip=np.array([x+dx,y+dy]);base=np.array([x,y]);vec=tip-base
        n=np.array([-dy,dx])/max(1,np.linalg.norm(vec))*width*side
        q=base+vec*.5
        a=curve([base,q+n,tip-.18*vec+n*.38,tip],15)
        b=curve([tip,tip-.29*vec-n*.15,q-n*.30,base],15)
        d.polygon([tuple(z) for z in np.vstack([a,b])],fill=146)
    for x,y,s in [(55,114,1),(169,253,-1)]:
        path([(x,y),(x+14*s,y-25),(x+1*s,y-46),(x+16*s,y-67)],2,174)
        path([(x+7*s,y-23),(x-2*s,y-30),(x-8*s,y-35),(x-13*s,y-45)],2,161)
        for dx,dy,L,V in [(7,-16,11,-15),(8,-30,-12,-12),(10,-40,14,-12),(-7,-36,-13,-6),(11,-51,-5,-12)]:
            leaf(x+dx*s,y+dy,L*s,V,s,3)
        for bx,by in [(16,-68),(-14,-46)]:
            for dx,dy in [(-5,-2),(-3,-6),(1,-8),(5,-4),(4,0),(0,-2)]:
                leaf(x+(bx+dx*.25)*s,y+by+dy*.25,dx*s,dy-3,s,2.5)
    return np.array(im,dtype=np.float32)/255
PAPER=wallpaper_tile()
def wall_paint(U,y,z,x,end,p):
    pal=p['pigment'];seed=p['seed'];height=p['room']['height'];half=p['room']['half_width']
    far=np.exp(-z*.40); v=fbm(U*1.7,y*2.1,418)
    shade=sat(.26+.66*far+.07*x/half)
    plaster=mix(rgb('81685f'),rgb(pal['plaster']),shade)
    plaster=plus(plaster,(v-.48)*23+(fbm(U*13,y*9,seed)-.5)*9)
    # Ragged ink registration and partly faded repeat under cornice.
    tx=np.mod(U/.51+.0012*np.sin(y*21),1)
    ty=np.mod((y-.96)/.606,1)
    motif=PAPER[(ty*(PAPER.shape[0]-1)).astype(int),(tx*(PAPER.shape[1]-1)).astype(int)]
    fade=.25+.74*noise(U*1.1,y*2.3,830)
    plaster=mix(plaster,rgb('836e5d'),motif*fade*.69)
    plaster=plus(plaster,-4*smooth(.018,0,np.abs(np.mod(U+.06,.52)-.26)))
    # Tongue-and-groove wainscot. Reflective rubbed crests on individual beads.
    slatid=np.floor((U+.031)/.145);t=np.mod(U+.031,.145)
    panel=mix(rgb('30494e'),rgb(pal['panel']),shade*.69+.15*hash2(slatid,0,305))
    panel=plus(panel,timber(y,U,88)*.47+(v-.5)*11)
    join=np.exp(-((t-.008)/.0048)**2)*-25+np.exp(-((t-.014)/.0046)**2)*15-np.exp(-((t-.020)/.0026)**2)*10
    panel=plus(panel,join)
    a=np.where((y<.938)[...,None],panel,plaster)
    cap=(y>=.890)&(y<.963)
    capval=np.interp(y,[.890,.896,.901,.907,.917,.923,.938,.942,.952,.96,.963],[-23,8,2,-14,4,12,4,-26,16,31,3])
    a=np.where(cap[...,None],plus(panel,capval+8),a)
    base=(y<.155)
    fond=plus(mix(rgb('303f40'),rgb('58675f'),shade*.65),timber(U,y,618)*.6)
    a=np.where(base[...,None],plus(fond,np.interp(y,[0,.014,.05,.106,.116,.124,.136,.148,.155],[-14,-2,0,0,-8,10,-5,9,0])),a)
    # Real cornice profile caps the paper.
    corn=height-y
    crown=mix(rgb('977e6e'),rgb('d1bca0'),shade*.86)
    mod=np.interp(corn,[.0,.014,.025,.035,.055,.063,.078,.087,.111,.125,.134],[0,15,-11,10,2,-8,9,19,-4,9,-18])
    a=np.where((corn<.134)[...,None],plus(crown,mod),a)
    return a
def panel_paint(u,v,width,height,p,near=False):
    # Both sides of a panel share its stile and rail, but grain changes direction at the joint.
    s=p['seed'];col=rgb(p['pigment']['door'])
    bg=np.broadcast_to(col,(*u.shape,3)).copy()
    if near:bg=mix(bg,rgb('293e42'),.51)
    rail=((v<.13)|((v>.835)&(v<1.03))|(v>height-.141))&(u>.087)&(u<width-.087)
    g_vertical=timber(v,u,s+188)
    g_horizontal=timber(u,v,s+31)
    a=plus(bg,np.where(rail,g_horizontal,g_vertical)*.70)
    a=plus(a,11*(fbm(u*9,v*3,s+63)-.49))
    for left,right in [(.088,width/2-.029),(width/2+.029,width-.088)]:
        for b,t in [(.145,.828),(1.036,height-.14)]:
            ed=np.minimum(np.minimum(u-left,right-u),np.minimum(v-b,t-v))
            inside=ed>=0
            bead=np.interp(ed,[0,.005,.010,.018,.025,.031,.038,.044,.050,.058,.07],[0,-24,-16,11,18,-10,-17,4,9,0,-3])
            # Grazing light strikes the right and lower bevels preferentially.
            facing=(np.minimum(right-u,v-b)<np.minimum(u-left,t-v))
            val=bead*(.52+.49*facing)
            a=plus(a,inside*(val-2.7))
            ridge=inside*np.exp(-((ed-.020)/.009)**2)
            rubbed=smooth(.61,.78,fbm(u*72,v*35,s+87))
            a=mix(a,rgb('a4916c'),ridge*rubbed*.27)
    joint=smooth(.0025,0,abs(np.minimum(u-.088,width-.088-u)))*rail
    return plus(a,-joint*17)
def floor_paint(x,z,q,p):
    m=p['mirror'];c=p['camera'];s=p['seed']
    stride=.235;board=np.floor((x+1.76)/stride);u=np.mod(x+1.76,stride)
    ft=z+.65+hash2(board,2,s)*2.8
    course=np.floor(ft/2.7);f=np.mod(ft,2.7)
    h=hash2(board,course,s)
    warmth=.32+.38*h+.1*np.exp(-z*.6)
    a=mix(rgb('755e54'),rgb(p['pigment']['floor']),warmth)
    grain=timber(z*.78+course*.16,x+course*.036,s+934)
    a=plus(a,grain+7*(fbm(x*4,z*1.8,s+12)-.5))
    # Two softly pointed cathedrals of grain per length of board.
    knot_z=ft/2.7-(course+.25+.49*h);knot_x=(u/stride-.23-.45*h)*1.7
    radius=np.sqrt((knot_z*6.4)**2+knot_x**2)
    rings=(.5+.5*np.sin(radius*44+2*noise(z*4,x*60,s)))**7
    a=plus(a,-8*rings*np.exp(-radius*1.58))
    a=plus(a,-np.exp(-(radius/.06)**2)*28)
    gap=np.minimum(u,stride-u)
    a=plus(a,-24*np.exp(-(gap/.0028)**2)+7*np.exp(-((u-.0068)/.0027)**2))
    a=plus(a,-17*np.exp(-(np.minimum(f,2.7-f)/.0041)**2))
    nails=(np.minimum(abs(u-.029),abs(u-.203))/.0036)**2+((np.minimum(f,2.7-f)-.038)/.0044)**2
    a=plus(a,-25*np.exp(-nails))
    # A brushy reflection from the virtual image below the floor.
    rx,ry,rz=q['rx'],q['ry'],q['rz'];rf=-c['z']/rz
    cx=c['x']+rf*rx;cy=-(c['y']+rf*ry)
    jitter=fbm(x*11,z*9,108);wide=fbm(x*3,z*12.1,857)
    rd=plate_boundary(cx+(.23*jitter-.1),cy+.43*(wide-.5),m)
    field=smooth(.52,-.12,rd)
    light_center=m['cx']+.55-.22*z
    lobe=np.exp(-((x-light_center)/(.61+.16*z))**2)*np.exp(-z*.10)
    flow=fbm(x*4.7+1.9*wide,z*15.1+1.8*jitter,362)
    bands=smooth(.43,.70,flow)
    fac=(.13+.25*field)*(.56+.44*h)+(.15+.20*bands)*lobe
    a=mix(a,rgb('bbd7bd'),sat(fac*p['marine_light']))
    # Warm islands of rubbed-through wax and tiny directional scratches.
    a=plus(a,(grain*.16+23*(flow-.5))*lobe)
    # Bench top projects a soft area-source shadow. Shadow and foot contacts share footprints.
    for sx in [m['cx']-.4,m['cx']+.65]:
        sy=1.80;t=(sy-.47)/sy
        ix=sx+(x-sx)*t;iz=z*t
        dx=np.maximum(np.maximum(1.34-ix,ix-1.70),0)
        dz=np.maximum(np.maximum(1.53-iz,iz-2.82),0)
        a=mix(a,rgb('343b3b'),.19*np.exp(-(dx**2+dz**2)/.017))
    for px in [1.39,1.65]:
        for pz in [1.62,2.74]:
            a=mix(a,rgb('363c39'),.50*np.exp(-((x-px)/.063)**2-((z-pz)/.082)**2))
    return a
def plate_boundary(x,y,m):
    from geometry import plate_distance
    return plate_distance(x,y,m)
