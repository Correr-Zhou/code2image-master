"""Room planes, sea glass, rubbed metal, waxed wood and marine illumination."""
import numpy as np
from PIL import Image
from pigment import *
from geometry import rays,door_intersection,plate_distance
from joinery import wall_paint,panel_paint,floor_paint,timber

def frame_and_plate(a,x,y,p,sea):
    m=p['mirror'];s=p['seed'];md=plate_distance(x,y,m)
    bottom=m['bottom'];top=bottom+m['height'];mc=m['cx'];width=m['width']
    u=(x-mc)/(width-.224)+.5; v=(top-.112-y)/(m['height']-.224)
    # Cast offset of the projecting frame against rear plaster, with a tighter contact shade.
    behind=plate_distance(x-.021,y+.041,m)
    a=mix(a,rgb('394e4d'),.48*(1-smooth(.006,.085,behind)))
    a=mix(a,rgb('2e4243'),.42*(1-smooth(.007,.023,behind)))
    nx=(plate_distance(x+.001,y,m)-plate_distance(x-.001,y,m))/.002
    ny=(plate_distance(x,y+.001,m)-plate_distance(x,y-.001,m))/.002
    along=x*ny-y*nx
    d=-md
    carving=np.interp(d,[0,.009,.013,.021,.028,.033,.048,.056,.064,.072,.079,.085,.093,.101],
                      [-26,-14,24,36,-3,-15,1,8,-18,-11,22,30,-15,-10])
    light=.7-.24*nx+.25*ny
    wood=plus(rgb('886c51'),carving*light+timber(along,d,s+530)*.68+12*ny-9*nx)
    patina=fbm(along*35,d*130,s+42)
    gild=(np.exp(-((d-.020)/.009)**2)+np.exp(-((d-.080)/.006)**2))
    wood=mix(wood,rgb('c8ac79'),gild*patina*.73)
    # Bead-and-reel milled in the cove; softened where the high points have worn down.
    bead=np.exp(-((d-.046)/.007)**2)*(.25+.75*np.cos(along*174+.6)**4)
    wood=plus(wood,bead*(11+19*patina))
    a=np.where((md<=0)[...,None],wood,a)
    inner=d>=.096
    if not np.any(inner):return a
    iu=u[inner];iv=v[inner];di=d[inner];ni=nx[inner];nj=ny[inner]
    # The silvered bevel tilts the apparent sea at each edge. Neighboring plaster and
    # dark joinery appear as cooler and warmer narrow reflected bands in the cut glass.
    bv=sat((.143-di)/.047)
    su=iu+ni*bv*.019;sv=iv-nj*bv*.025
    ix=np.int32(sat(su)*(sea.shape[1]-1));iy=np.int32(sat(sv)*(sea.shape[0]-1))
    glass=sea[iy,ix].astype(np.float32)
    reflection_color=mix(rgb('4d6468'),rgb('e7d6b3'),sat(.58+.38*nj-.33*ni))
    glass=mix(glass,reflection_color,bv*(.56+.16*np.sin(bv*6)))
    # The front edge catches a fine clean glint, then tarnished patches just behind it.
    glass=plus(glass,25*np.exp(-((di-.142)/.0024)**2)-22*np.exp(-((di-.10)/.003)**2))
    ox=fbm(iu*109,iv*128,528)
    salty=(.004+.027*noise(iu*21,iv*31,414)+.012*ox)
    foxing=(1-smooth(salty-.008,salty+.003,di-.102))*smooth(.45,.70,ox)
    glass=mix(glass,rgb('605e52'),foxing*.58)
    # A breath of reflected room tone at the shoulders makes the mirror a surface.
    veil=np.exp(-((iu+.62*iv-.10)/.074)**2)*np.exp(-iv*4)
    glass=mix(glass,rgb('f5e8cf'),veil*.15)
    a[inner]=glass
    # Crest lies against glass; only the inner bright facet reflects its white foam.
    fy=(y-top+.112)/(m['height']-.224)+.42
    strike=np.exp(-((x-(mc+width/2-.103))/.078)**2-(fy/.066)**2)
    a=mix(a,rgb('e4efd3'),strike*(1-smooth(.128,.153,d))*.84*p['marine_light'])
    return a

def surface(q,p,sea):
    x,y,z=q['x'],q['y'],q['z'];end=q['end'];side=q['side'];floor=q['floor']
    a=np.empty(x.shape+(3,),np.float32)
    m=p['mirror'];s=p['seed'];r=p['room']
    wmask=side|end
    if np.any(wmask):
        xx,yy,zz,e=x[wmask],y[wmask],z[wmask],end[wmask]
        U=np.where(e,xx,zz)
        wall=wall_paint(U,yy,zz,xx,e,p)
        # Source samples on the mirror have positive incidence only on the receiving planes.
        irradiance=np.zeros_like(xx)
        for lx,ly in [(m['cx']-.7,1.65),(m['cx']+.81,1.8),(m['cx']+.93,1.34)]:
            dx=lx-xx;dy=ly-yy;dz=.15-zz;dd=dx*dx+dy*dy+dz*dz+.15
            facing=np.where(e,dz/np.sqrt(dd),-np.sign(xx)*dx/np.sqrt(dd))
            irradiance+=np.maximum(facing,0)/(1.8+dd)
        dist=plate_distance(xx,yy,m)
        xcontact=m['cx']+m['width']/2-.112
        sidepool=np.exp(-np.maximum(0,dist)/.30)*(.09+.15*np.exp(-((xx-xcontact)/.53)**2))
        low=np.exp(-((xx-m['cx']-.55)/.93)**2)*np.exp(-((yy-.44)/.54)**2)*.28
        # Broad reflected wavelets skim the end wainscot, disappearing into the dado cap.
        veining=fbm(xx*3.2,yy*19,257)
        marine=((.29*irradiance)+e*(sidepool+low*(.54+.71*veining)))*p['marine_light']
        wall=mix(wall,rgb('b4cfb4'),marine)
        # Corner and base contact deepen around, rather than through, the source.
        corner=np.where(e,np.maximum(r['half_width']-abs(xx),0),zz)
        wall=plus(wall,-15*np.exp(-corner/.100)-12*np.exp(-yy/.075))
        # Oblique grazing light from the glass catches the boundary of the right
        # wall. The ajar leaf casts a broad physical shadow on the left-hand wall.
        sa,ca=np.sin(r['door_angle']),np.cos(r['door_angle'])
        blocked=np.zeros_like(xx)
        for lx,ly in [(m['cx']-.72,2.1),(m['cx']+.72,1.62),(m['cx'],1.1)]:
            lx0=lx+r['half_width']-.023;lz=.12-r['hinge_z']
            den=ca*(xx-lx)+sa*(zz-.12)
            t=-(ca*lx0+sa*lz)/np.where(abs(den)<1e-8,1e-8,den)
            hitu=sa*(lx0+t*(xx-lx))-ca*(lz+t*(zz-.12))
            hitv=ly+t*(yy-ly)
            blocked+=smooth(-.13,.07,hitu)*smooth(1.02,.82,hitu)*smooth(2.43,2.28,hitv)*((t>0)&(t<1))/3
        wall=mix(wall,rgb('34424b'),blocked*.43*(~e))
        # Project the milk-glass shade back onto the wall from the area source.
        lamp_shadow=np.zeros_like(xx)
        for lx,ly in [(m['cx']-.41,1.64),(m['cx']+.26,1.92),(m['cx']-.16,2.14)]:
            t=(r['half_width']-.202-lx)/(r['half_width']-lx)
            iz=.1+(zz-.1)*t;iy=ly+(yy-ly)*t
            lamp_shadow+=np.exp(-((iz-1.93)/.104)**2-((iy-2.126)/.107)**2)/3
        wall=mix(wall,rgb('635e55'),lamp_shadow*(~e)*(xx>0)*.42)
        if np.any(e):
            wall[e]=frame_and_plate(wall[e],xx[e],yy[e],p,sea)
        # Side-room doors. The ajar door and its shaded opening replace one stationary leaf.
        for sign,centers in [(-1,[1.24]),(1,[.86,3.27,5.92])]:
            for cz in centers:
                oz=zz-cz
                casing=np.minimum(.506-abs(oz),2.39-yy)
                mask=(~e)&(xx*sign>0)&(casing>-.036)
                if not np.any(mask):continue
                ed=casing[mask];vv=yy[mask];du=oz[mask]
                c=wall[mask]
                mould=np.interp(ed,[0,.004,.012,.022,.03,.038,.044,.055,.063,.072,.076],[0,-13,10,16,-6,4,13,-11,3,-17,-23])
                mould+=np.where(du>0,6,-4)
                c=mix(c,rgb('374643'),np.exp(-(ed/.018)**2)*.44)
                casingcolor=plus(rgb('8e836f'),mould+timber(vv,du,s+45)*.48)
                c=np.where((ed>=0)[...,None],casingcolor,c)
                leaf=ed>.076
                if np.any(leaf):
                    u=.43+du[leaf];v0=vv[leaf]
                    dc=panel_paint(u,v0,.86,2.314,p)
                    dc=mix(dc,rgb('a3b9a4'),.12*np.exp(-zz[mask][leaf]*.41))
                    c[leaf]=dc
                wall[mask]=c
        # An ordinary jamb receives the ajar leaf, the beyond-room stays in penumbra.
        jamb=(~e)&(xx<0)&(zz>=r['hinge_z']-.925)&(zz<r['hinge_z']+.055)&(yy<2.405)
        edge=np.minimum(np.minimum(zz-(r['hinge_z']-.925),r['hinge_z']+.055-zz),2.405-yy)
        wall=np.where(jamb[...,None],mix(rgb('28393c'),rgb('756955'),np.exp(-((edge-.018)/.022)**2)),wall)
        # Ambient shadow towards the viewer, spreading up from the near return.
        shade=np.where(xx<0,.40,.24)*(1-np.exp(-np.maximum(zz,0)*.51))
        a[wmask]=mix(wall,rgb('303b42'),shade)
    if np.any(floor):
        fq={k:q[k][floor] for k in ['rx','ry','rz']}
        a[floor]=floor_paint(x[floor],z[floor],fq,p)
    ceil=~wmask&~floor
    if np.any(ceil):
        xx,zz=x[ceil],z[ceil]
        c=mix(rgb('ac988c'),rgb('d3c5ac'),.32+.46*np.exp(-zz*.6))
        a[ceil]=plus(c,14*(fbm(xx*2,zz*2.6,s+411)-.5))
    u,v,door=door_intersection(q)
    if np.any(door):
        dc=panel_paint(u[door],v[door],.88,2.34,p,True)
        relief=sat(u[door]/.88)**1.8
        dc=mix(dc,rgb('758577'),.12*relief+.024*smooth(1.82,2.4,v[door]))
        dc=plus(dc,8*np.exp(-((u[door]-.875)/.0043)**2))
        # The brass knob blocks marine light from high on its right.
        shadow=np.exp(-((u[door]-.753)/.057)**2-((v[door]-.978)/.066)**2)
        dc=mix(dc,rgb('1e3139'),.52*shadow)
        a[door]=dc
    return a
