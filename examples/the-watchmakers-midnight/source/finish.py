"""Local finishing tools: turning, bridge engraving, nap and rocked burr."""
from geometry import *
from movement import disk
import engraving
from PIL import Image
from scipy.ndimage import gaussian_filter
import math

def traced_ring(d,origin,r,z,wire,material,frame=IDENTITY):
    a=np.linspace(0,2*pi,242)
    curve=np.array(origin)+np.stack([r*cos(a),r*sin(a),np.full_like(a,z)],-1)@frame
    d.tube(curve,wire,material,8,guide=frame[2])

def screw(d,xy,z,r,phase,seat=True):
    """Countersink, burnished bevel and two faces of the interrupted head."""
    if seat:
        d.lathe((*xy,z-.001),[(r*1.28,0),(r*1.31,.003),(r*1.22,.006),(r*.95,.002)],13,segments=60)
    d.lathe((*xy,z),[(r*.98,0),(r,.005),(r*.84,.010),(.0001,.010)],20,segments=64)
    # The dark slot has a lip cut into one facing edge.
    a=np.array([cos(phase),sin(phase)])
    b=np.array([-a[1],a[0]])
    for t0,t1,h0,h1,mat in [(-.12,.085,.0104,.0104,21),(.085,.138,.0104,.011,23)]:
        pts=[]
        for t,h in [(t0,h0),(t1,h1)]:
            lng=(.87**2-t*t)**.5
            pair=xy+np.array([-lng*r*a+t*r*b,lng*r*a+t*r*b])
            pts.append(np.column_stack([pair,np.full(2,z+h)]))
        pts=np.array(pts)
        d.grid(pts,np.broadcast_to(UP,pts.shape),pts[:,:,:2],mat)

def bearing(d,xy,z,r):
    d.lathe((*xy,z),[(r,0),(r,.008),(r*.86,.013),(r*.55,.014),(r*.44,.004)],13,segments=76)
    d.lathe((*xy,z+.003),[(r*.47,0),(r*.46,.004),(r*.37,.009),(r*.22,.014),(.0001,.015)],18,segments=60)
    disk(d,xy,z+.015,r*.12,.003,14,b=.0007)

def hinge_leaf(d,center,L,xc,width):
    # Each strap hugs the rising lid surface and broadens around its pivot.
    yy=np.array([-.976,-.956,-.932,-.894,-.859,-.837,-.826])
    zz=np.array([.058,.064,.041,.023,.019,.016,.014])
    half=width*np.array([1.,1.,.79,.72,.91,.77,0.26])
    x=xc+half[:,None]*np.array([-1,1])
    q=np.stack([x,np.tile(yy[:,None],(1,2)),np.tile(zz[:,None],(1,2))],-1)
    d.grid(q,np.broadcast_to(UP,q.shape),q[:,:,:2],16,L,center)
    o=center+np.array([xc,-.861,.018])@L
    d.lathe(o,[(.021,0),(.021,.003),(.017,.009),(.001,.010)],23,L,56)

def details(d,center,L,hinge,p):
    # Raised rolling at the case lip and the turn-under at its underside.
    for r,z,b,mat in [(.946,.272,.0065,12),(.892,.253,.005,5),(.880,.201,.007,14),
                      (.977,.081,.006,12),(.981,.091,.004,14)]:
        traced_ring(d,(0,0,0),r,z,b,mat)
    for xc in [-.224,.192]:
        hinge_leaf(d,center,L,xc,.048)
        path=np.array([[xc,.812,.193],[xc,.858,.211],[xc,.908,.244],[xc,.936,.264]])
        d.tube(path,.038,16,10)
    for x in [-.317,.302]:
        d.lathe(hinge+[x,0,0],[(.057,0),(.057,.005),(.041,.012),(.023,.014),(.001,.014)],20,axis_frame([1,0,0]),64)
    # Scribed index, overcoil, regulator arm and compensation screws on the balance.
    c=np.array([-.28,-.32])
    t=np.linspace(.10,2*pi*6.7,804);r=.039+.148*(t-t[0])/(t[-1]-t[0])
    q=np.stack([c[0]+r*cos(t),c[1]+r*sin(t),t*0+.261],-1)
    d.tube(q,.0021,14,6)
    for k in range(12):
        a=k*2*pi/12+.14
        r=.293
        xy=c+r*np.array([cos(a),sin(a)])
        disk(d,xy,.258,.014,.011,13,.003)
    angle=np.linspace(.21,1.72,90)
    path=np.stack([c[0]+.231*cos(angle),c[1]+.231*sin(angle),angle*0+.277],-1)
    d.tube(path,.0055,5,8)
    for a in np.linspace(.23,1.70,17):
        i=round((a-.23)/1.47*16)
        R=np.array([.233,.260 if i%4==0 else .249])
        d.tube(np.stack([c[0]+R*cos(a),c[1]+R*sin(a),R*0+.277],-1),.002,12,6)
    pxy=c+np.array([.142,.156])
    d.tube(np.array([[c[0],c[1],.299],[c[0]+.09,c[1]+.094,.300],[*pxy,.285],
                     [pxy[0]+.016,pxy[1]+.018,.279]]),.011,5,8)
    for xy,z,r in [((-.28,-.32),.297,.057),((-.35,.20),.256,.043),
                   ((.21,.34),.268,.044),((.38,-.12),.268,.040)]:
        bearing(d,xy,z,r)
    for x,y,z,r,a in [(-.630,-.455,.296,.047,.76),(-.606,.404,.256,.043,2.2),
                       (.724,-.07,.267,.047,-.34),(.565,.414,.267,.038,.88),
                       (.273,-.553,.296,.051,-.20),(.584,-.407,.296,.035,.49),
                       (-.55,.617,.185,.033,-1.08),(-.79,.028,.185,.035,.35),
                       (.018,.759,.185,.031,1.2),(.029,-.799,.185,.032,-.7)]:
        screw(d,np.array([x,y]),z,r,a)
    # A split winding click at the edge of the ratchet wheel.
    pts=np.array([[.107,-.667,.267],[.077,-.624,.273],[.081,-.565,.278],
                  [.1,-.526,.280],[.126,-.507,.282]])
    d.tube(pts,.009,5,8)
    for xy,r in [((.273,-.553),.157),((.584,-.407),.117)]:
        for f in [.55,.79,.93]:
            traced_ring(d,(*xy,0),r*f,.295,.0022,14)
    # A narrow threadlike selvedge runs along the cloth's exposed rim.
    v=np.linspace(-6,6,600)
    edge=-2.80-.28*v+.15*sin(1.8*v)+.18*cos(.60*v)
    for u in [.019,.046]:
        x=edge+u
        z=cloth_height(x,v)*(.31+.69*np.clip(u/.65,0,1))+.0035
        d.tube(np.column_stack([x,v,z]),.0035,25,6)

def angular(x):
    return np.arctan2(sin(x),cos(x))

def surfaces(tone,mat,u,v,x,y,z,n,metal,direct,beam,shadow,high,broad,p):
    """Depth-masked scrapes of each metal and the two dark supports."""
    r=np.hypot(u,v)
    a=np.arctan2(v,u)
    tau=2*pi
    # Cloth: crossing yarn goes over two weft picks and dives under a third.
    cloth=mat==2
    if np.any(cloth):
        U=x+.19*y+.065*sin(1.7*y)+.027*z
        V=y-.16*x+z*.63+.031*sin(x*1.11)
        warp=.5+.5*cos(tau*(U*59+.19*sin(V*15)+.03*sin(U*192)))
        weft=.5+.5*cos(tau*(V*69+.15*sin(U*26)+.09*sin(V*102)))
        over=.5+.5*sin(tau*(U*59-V*69)/3)
        fibre=(warp**3.7*over+weft**3.7*(1-over))-.285
        selv=np.clip(1-u/.11,0,1)
        hbone=np.cos(tau*(U*20+np.abs((V*2.3)%1-.5)*9))
        cloth_tone=tone*(.98+.36*fibre+.060*hbone+.075*sin(U*83+cos(V*5))+
                         .045*sin(V*44+1.3*sin(U*3))+.16*selv*weft)
        tone=np.where(cloth,cloth_tone,tone)
    wood=mat==1
    if np.any(wood):
        streak=np.sin(120*y+3*sin(x*1.24)+.8*sin(y*18+cos(x*.62)))
        tone=np.where(wood,tone*(.79+.18*streak+.12*cos(240*y+3.7*sin(x)))+
                      .004*beam*np.maximum(streak,0)**5,tone)
    # Short, unequal burnishings leave alternating stripes along turning metal.
    case=((mat==3)|(mat==12))&(np.hypot(x,y)<1.04)
    angle=np.arctan2(y,x)
    lit=exp(-(angular(angle+2.14)/.66)**2)
    return_glint=exp(-(angular(angle-.42)/.51)**2)
    silver=.41+.56*lit+.19*return_glint
    body=metal*silver+.012
    body+=lit*(.39*exp(-((z-.252)/.028)**2)+.38*exp(-((z-.134)/.040)**2))
    body+=.23*exp(-(angular(angle+1.09)/.22)**2-((z-.17)/.047)**2)
    body+=.29*return_glint*exp(-((z-.243)/.027)**2)
    milling=(.5+.5*sin(angle*224+4.4*z))**3
    body+=.12*(milling-.36)*exp(-((z-.105)/.033)**2)*(.25+.75*lit)
    body+=(.009*cos(a*353+z*75)+.008*sin(z*1800+sin(9*a)))*(.3+.7*lit)
    tone=np.where(case,body,tone)
    tone=np.where((mat==12)&case,body*1.10+.14*lit,tone)
    # Recessed casing has overlapping circles of pearlage, rubbed faint in shade.
    pad=mat==7
    row=np.floor((y+.9)/.096)
    px=((x+.94+row*.051)/.139)%1-.5
    py=((y+.9)/.096)%1-.5
    circle=np.hypot(px,py*.69)
    perlage=.5+.5*cos(circle*73+.9*cos(px*7))
    floor=(.063+.160*direct*shadow*beam)*(.8+.23*perlage+.17*px)
    floor*=.61+.39*np.clip((.886-np.hypot(x,y))/.11,0,1)
    tone=np.where(pad,floor,tone)
    # Dish: a half-tone brushed along the work, circular engine cutting, and stamps.
    lid=mat==4
    if np.any(lid):
        q=r[lid];t=a[lid];U=u[lid];V=v[lid]
        arc=exp(-(angular(t-1.92)/.55)**2)
        soft=exp(-((U+.44+.15*V+.09*V*V)/.48)**2)
        darkface=.017+.066*soft+.021*exp(-((U-.38+.2*V)/.16)**2)*(.65-.3*V)
        # Dished return of the inside wall; each change follows a turned radius.
        wall=exp(-((q-.919)/.036)**2)
        nail=exp(-((q-.978)/.010)**2)
        darkface+=wall*(.012+.21*arc)+nail*(.038+.68*arc)
        darkface+=exp(-((q-.957)/.008)**2)*(.031+.36*arc)
        darkface+=.091*arc*np.clip((q-.89)/.09,0,1)
        darkface-=.030*exp(-((q-.938)/.008)**2)*(.4+.6*arc)
        scrape=cos(q*340+1.9*sin(3*t)+.36*sin(t*21))
        darkface+=.011*scrape*(.28+.72*soft)*(.42+.58*q)
        # A dim second reflection is interrupted by the rolled rim.
        darkface+=.030*exp(-((U+.62+.105*sin(3*V))/.175)**2)*np.clip((.97-q)*9,0,1)
        incision=engraving.sample('lid',U,V)
        darkface+=incision*(.042+.074*soft+.042*arc)
        tone[lid]=darkface
    bridge=(mat==15)|(mat==16)
    if np.any(bridge):
        U=x[bridge];V=y[bridge];N=n[:,:,2][bridge]
        m=metal[bridge]
        sweep=.5+.5*cos(2*pi*(U*3.6+V*1.4+.85*(U*U+V*V)))
        satin=.62+.31*sweep+.045*cos(2*pi*(U*131+V*26))
        b=(.095+.60*m+.20*beam[bridge])*satin
        tonality=.77+.23*exp(-((U+.42+.50*V)/.5)**2)
        inc=engraving.sample('bridge',U,V)
        tone[bridge]=b*tonality+.15*inc
    gold=(mat==8)|(mat==26)
    brushed=.040*sin(2*pi*(r*111)+.73*cos(4*a))
    tone=np.where(gold,(.085+.94*metal+.17*beam*shadow)*(1+brushed)+.09*high,tone)
    # On the large wheel a short scraped sector rolls through the teeth and
    # dies on either side of a bridge. Most of the top still holds the burr.
    train=mat==26
    if np.any(train):
        X=x[train]+.35;Y=y[train]-.20
        rad=np.hypot(X,Y)/.359
        theta=np.arctan2(Y,X)
        sector=exp(-(angular(theta+2.77)/.63)**2)
        phase=(.5+.5*cos(56*theta))**.8
        tips=np.clip((rad-.80)/.17,0,1)**.88
        inside=exp(-((rad-.776)/.018)**2)
        glint=sector*(.115+.56*tips+.25*inside)*(.80+.20*phase)
        sweep=(.86+.14*cos(theta+2.80))+.15*sector
        lathe_mark=.021*cos(rad*213+.4*sin(3*theta))*sector
        tone[train]=tone[train]*sweep+glint+lathe_mark
    # Wheel bosses, blue-steel screw heads, jewel cup and incised slots.
    tone=np.where(mat==13,.13+1.09*metal+.30*high,tone)
    tone=np.where(mat==14,.055+.72*metal+.17*broad,tone)
    tone=np.where(mat==17,.13+.70*metal+.087*cos(8*a-.7)+.031*cos(r*1440),tone)
    tone=np.where(mat==18,.021+.25*metal+.22*high,tone)
    tone=np.where(mat==20,.095+.93*metal+.15*high,tone)
    tone=np.where(mat==21,.025+.05*beam,tone)
    tone=np.where(mat==23,.24+1.14*metal,tone)
    tone=np.where(mat==22,.042+1.07*metal+.078*cos(38*a),tone)
    tone=np.where(mat==25,.028+.064*beam*shadow+.017*cos(y*381),tone)
    return np.clip(tone*p['burnish'],0,1)

def impression(tone,ids,p):
    """The intact plate prints almost black. Density of burrs drops in worked
    metal. Coarse scraper pressure and microscopic tooth are separate scales."""
    rng=np.random.default_rng(p['seed'])
    h,w=tone.shape
    ink=np.asarray(p['ink'],dtype='f')
    paper=np.asarray(p['paper'],dtype='f')
    def ground_field(div):
        nh,nw=max(3,h//div),max(3,w//div)
        a=rng.normal(0,1,(nh,nw)).astype('f')
        return np.asarray(Image.fromarray(a).resize((w,h),Image.Resampling.BICUBIC))
    pressure=.042*ground_field(28)+.022*ground_field(80)+.025*ground_field(9)
    density=np.clip(tone*(1+pressure),0,1)
    grain=rng.normal(0,1,(h,w)).astype('f')
    raised=.52*grain+1.08*gaussian_filter(grain,.72)+.21*ground_field(3)
    kind=np.clip(np.sqrt(density),0,1)
    # Deep pits retain ink even under half scraping; polished high lights lose
    # both pits and the little islands of raised copper between them.
    pits=np.maximum(0,raised-.41)**1.28
    valleys=np.maximum(0,-raised-.30)**1.18
    burr=(.18*valleys-.25*pits)*np.sqrt(density*(1-density))*p['rocker_grain']
    proof=np.clip(density+burr+.021*kind*grain+.00095*grain,0,1)
    hue=proof**.96
    out=np.uint8(np.clip(ink+(paper-ink)*hue[:,:,None],0,255))
    return Image.fromarray(out)
