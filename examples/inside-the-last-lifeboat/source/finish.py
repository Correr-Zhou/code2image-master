"""Surface families and hand-built marine details aligned to the selected geometry."""
from draw import *
from voyage import curve,cast_wave,port
from xml.sax.saxutils import escape
def label(x,y,txt,size,color,tracking=0,extra=''):
    return f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-family="DejaVu Sans" font-size="{size}" letter-spacing="{tracking}" {extra}>{escape(txt)}</text>'
def plabel(v,p,txt,size,col,tracking=.6):
    x,y=v(p);return label(0,0,txt,size,col,tracking,f'transform="translate({x:.2f} {y:.2f}) rotate(-10.5)"')
def dome(v,detail):
    s=''
    # Exposed wheelhouse rises out of the enclosed upper hull, aligned with helm.
    def pr(out,y,c,e='none',sw=0):return port(v,out,y,c,e,sw)
    frame=[(.96,2.21),(1.27,2.51),(1.49,2.62),(2.70,2.61),(3.05,2.48),(3.40,2.05),(3.36,1.93)]
    s+=pr(frame,.28,'#a65338','#4d4943',1.3)
    pane=[(1.19,2.26),(1.43,2.49),(1.53,2.54),(2.65,2.53),(2.92,2.40),(3.15,2.12)]
    s+=pr(pane,.30,'#243f49','#4a4d43',1.4)
    s+=plane(v,[(1.45,-.57,2.60),(2.67,-.56,2.60),(2.71,.3,2.61),(1.48,.31,2.62)],'#edac7c')
    s+=tr(v,[(1.46,.32,2.60),(2.69,.32,2.60),(3.01,.32,2.46)],'#ffd195',2.3)
    for x,z in [(1.77,2.21),(2.20,2.15),(2.64,2.10)]:s+=tr(v,[(x,.32,z),(x+.05,.32,2.54)],'#a36748',3.)
    if detail:
        for x in [1.59,1.97,2.41,2.80]:s+=tr(v,[(x,.34,2.42),(x+.08,.34,2.50)],'#8aa9a7',1.05)
        # Light/mast and resilient antenna are grounded in small bolted bases.
        for x,y,t,h in [(.56,-.3,2.35,.63),(3.04,-.18,2.33,.41)]:
            s+=cub(v,x-.055,y-.05,t,.11,.10,.08,('#384955','#4b5452','#e0a572'))
            s+=tr(v,[(x,y,t+.08),(x-.08,y,t+h)],'#d6c7a3',1.65)+circ(*v((x-.08,y,t+h)),1.45,'#d8c6a0')
        s+=cub(v,1.50,-.20,2.63,.16,.13,.11,('#735e4f','#745c49','#d39868'))
        q=v((1.59,-.13,2.82));s+=circ(*q,4.0,'#c8783f')+circ(q[0]-.7,q[1]-.9,2.3,'#ffdda0')
    return s
def deck_gear(v,detail):
    # Lift eyes, handrails and hatch on the opposite roof slope.
    s=''
    for x in [-3.5,-2.53,-1.54,-.57]:
        a=(x,.01,hull(x,90)[2]+.01);b=(x+.62,.01,hull(x+.62,90)[2]+.01)
        pa,pb=v(a),v(b);s+=path(f'M{pa[0]} {pa[1]}l0 -3q0 -4 4 -4L{pb[0]-3} {pb[1]-7}q3 0 3 4v3','none','#263e46',2.2)
    if detail:
        for x0,x1 in [(-4.78,-4.24),(-.14,.62),(3.71,4.03)]:
            ps=[hull(x0,76),hull(x1,76),hull(x1,99),hull(x0,99)]
            s+=plane(v,ps,'#bf5e42','#754c3f',1.12)+tr(v,ps[:2],'#e49165',1.4)
    return s
def construction(v):
    return dome(v,False)+deck_gear(v,False)
def polarrange():
    r=random.Random(317);s=''
    # Global graphite silhouettes are soft at long distance; nearest ice has angular planes.
    distant=[(-20,211),(45,189),(74,196),(118,170),(147,180),(169,155),(194,167),(230,141),(251,145),(280,119),(309,131),(331,124),(351,144),(389,139),(437,165),(468,153),(510,166),(560,150),(628,155),(675,135),(725,143),(758,128),(813,141),(872,119),(894,128),(937,105),(971,126),(1008,117),(1076,138),(1120,129)]
    def rough(pts,amp):
        a=[]
        for (x,y),(xx,yy) in zip(pts,pts[1:]):
            n=max(1,int((xx-x)/5));a.extend([(x+(xx-x)*j/n,y+(yy-y)*j/n+(r.uniform(-amp,amp) if j else 0)) for j in range(n)])
        return a+[pts[-1]]
    pts=rough(distant,2)
    s+=poly(pts+[(1120,251),(-30,249)],'#54717a')
    for i in [3,5,7,9,11,15,18,20,22,24,26]:
        if i>=len(distant)-1:continue
        (xa,ya),(x,y),(xb,yb)=distant[i-1:i+2]
        zz=r.uniform(14,33);s+=poly(rough([(xa,ya),(x,y),(xb,yb)],1.5)+[(x+6,y+zz),(x+2,y+zz*.36),(x-9,y+zz*.55),(x-8,y+8)],'#879c9e')
    s+=path('M-20 230Q120 204 253 214T535 209Q785 194 1120 196V295H-20Z','#506e77')
    for i in range(25):
        x=r.uniform(-125,1120);y=r.uniform(154,222);ln=r.uniform(32,200)
        s+=path(f'M{x} {y}q{ln*.45} -4 {ln} -2','none',mix('#617c81','#97acaa',r.random()*.42),r.uniform(.45,1.4))
    return s
def sky(detail=True):
    s=path('M0 0H1100V619H0Z','url(#sky)')
    # Wind-sheared vapor on one side of the sky, lower values behind the type.
    r=random.Random(P['ocean_seed']-70)
    s+=path('M0 87Q101 79 221 96T522 102Q633 89 701 91Q572 107 519 112Q305 136 178 117Q69 104 0 110Z','#223b4c')
    s+=path('M568 75Q718 58 848 70Q986 77 1110 36V71Q1004 106 860 91Q716 80 568 75Z','#263e4e')
    for _ in range(96):
        x=r.uniform(5,1100);y=r.uniform(5,144);op=r.uniform(0,.35)
        s+=circ(x,y,r.uniform(.28,.8),mix('#213b4b','#c4d4c6',op))
    s+=polarrange()
    # Distant waves climb toward the right, with whitecaps describing turns.
    for j in range(4):
        y=214+j*24;co=['#395d6a','#305565','#294e60','#23475a'][j]
        pts=[(x,y+10*sin(x/(115-j*9)+j*1.7)+6*sin(x/43+j)+13*sin(x/235+1.1*j)) for x in ran(-10,1110,165)]
        s+=poly(pts+[(1110,620),(-10,620)],co)
        for q in range(26):
            x=r.uniform(-50,1100);ln=r.uniform(8,57)
            a=[(xx,y+10*sin(xx/(115-j*9)+j*1.7)+6*sin(xx/43+j)+13*sin(xx/235+1.1*j)+.75*sin(xx/2)) for xx in ran(x,x+ln,20)]
            if q%3:s+=line(a,mix(co,'#b9ccbe',.32 if j<2 else .48),r.uniform(.3,1))
    return s
def mist(v):
    r=random.Random(710);s=''
    # Far streaks terminate over open water, separate from foreground spray.
    for j in range(180):
        x=r.uniform(-20,1120);y=r.uniform(122,375);size=r.uniform(.23,.76)
        if y<165 and r.random()<.6:continue
        s+=line([(x,y),(x+size*4,y-size*2)],mix('#496572','#c1cebe',r.random()*.39),size)
    return s
def sea_marks():
    from voyage import cast_wave
    r=random.Random(P['ocean_seed']+723);s=''
    # Slender, tapered bands: shadows on the water face gather into longer curves in the foreground.
    for i in range(470):
        x=r.uniform(-80,1090);lt=r.uniform(7,100);off=r.uniform(7,245);w=r.uniform(.55,4.3)*min(1,(off+30)/90)
        phase=r.uniform(0,6.28);di=r.uniform(-.15,.15)
        def yy(q):return cast_wave(q)+off+(5+off*.025)*sin(q/33+phase)+(q-x)*di
        a=[(q,yy(q)) for q in ran(x,x+lt,12)]
        b=[(q,yy(q)+w*(sin(max(0,min(1,(q-x)/lt))*pi))**.75) for q in ran(x+lt,x,12)]
        s+=poly(a+b,r.choice(['#285366','#1c4254','#3e6876','#2e5769','#527985','#16374b']))
    # Folded whitewater: multiple connected islands whose shapes follow the local crest.
    def wl(x):return cast_wave(x)+2.8*sin(x*.073)+1.6*sin(x*.181)+.9*sin(x*.533)
    def crossing(x):
        return max(.17,math.exp(-((x-128)/92)**2),.90*math.exp(-((x-906)/86)**2),.55*math.exp(-((x-1072)/110)**2))
    for i in range(590):
        x=r.uniform(-12,1110);intensity=crossing(x)
        if r.random()>intensity:continue
        y=wl(x)+r.gauss(.5,3.9)*intensity;length=r.uniform(3,25)*intensity
        xr=x+length;yr=y+wl(xr)-wl(x);hh=r.uniform(.4,2.2)
        s+=path(f'M{x} {y}Q{x+length*.35} {y-hh*2} {xr} {yr}Q{x+length*.42} {y+hh*2} {x} {y}Z',r.choice(['#9ebeb8','#d1dcd0','#7ba5aa','#b2ccbd']))
    for x0,amp in [(103,1.0),(167,.55),(901,.95),(965,.64),(1057,.46)]:
        # Ballistic arc seeded at the water/hull contact; gust accelerates droplets toward lee.
        for i in range(int(180*amp)):
            x=x0+r.gauss(0,19);y=wl(x);t=r.uniform(.03,.55);vx=r.uniform(-60,-13);vz=r.uniform(13,103)*amp
            xx=x+vx*t;yy=y-vz*t+68*t*t
            s+=line([(xx,yy),(xx-1.8*t,yy+.6*t)],r.choice(['#c2d6c9','#8eb4b4','#d1dbcd']),r.uniform(.45,1.6))
    return s
def glisten(v):
    s='';r=random.Random(5621)
    # Enamel panels follow hull radii. Build lengthwise strakes and sheer rail only on intact plating.
    for x0,x1 in [(-5.42,-4.04),(3.31,5.53)]:
        for theta,col,width in [(-39,'#122c38',4.2),(-37,'#75908c',1.05),(-9,'#914638',1.75),(-7,'#d38460',.9),(33,'#b45a43',1.0),(62,'#e9996c',.9)]:
            s+=tr(v,[hull(x,theta,-.02) for x in ran(x0,x1,50)],col,width)
        for theta,co in [(-10,'#efb07f'),(36,'#f3af7d')]:
            for x in ran(x0+.05,x1-.05,17):s+=circ(*v(hull(x,theta,-.025)),.92,co)
    for x in [-5.02,-4.49,3.68,4.32,4.94]:
        a=[hull(x,t,-.012) for t in ran(-45,82,44)]
        s+=tr(v,a,'#945343',.86)
    # Two white signal slashes on the intact bow bend with its skin.
    for off in [0,.29]:
        pts=[hull(3.95+off+.12*(t-15)/40,t,-.018) for t in ran(10,51,18)]
        pts+= [hull(4.10+off+.12*(t-15)/40,t,-.018) for t in ran(51,10,18)]
        s+=plane(v,pts,'#f4c395')
    # Separate roof laminates, panel welds, quarter-turn fasteners.
    for t in [71,75,85]:
        s+=tr(v,[hull(x,t,-.009) for x in ran(-4.6,3.54,80)],'#a8644a' if t==71 else '#eea774',.7)
    for x in [-3.51,-2.05,-.58,.87,2.23]:
        s+=tr(v,[hull(x,t,-.02) for t in ran(65.7,88,12)],'#ae704f',1.1)
        for t in (68,79,86):s+=circ(*v(hull(x+.035,t,-.016)),.85,'#e9b18b')
    # Salt drips and edge abrasions appear on exposed skin only, with the keel kept dark.
    for i in range(430):
        x=r.choice([r.uniform(-5.29,-4.07),r.uniform(3.34,5.36),r.uniform(-4,3.2)]);a=r.uniform(-40,86)
        if -4.04<x<3.32 and -26<a<66:continue
        ln=r.uniform(.015,.095)
        col=mix('#c47250','#eabaa0',r.uniform(.03,.78)) if a>-15 else '#688080'
        if i%5:s+=tr(v,[hull(x,a,-.012),hull(x+ln,a+r.uniform(-.7,.7),-.012)],col,r.uniform(.4,1.3))
        else:s+=tr(v,[hull(x,a,-.013),hull(x-.018,a-2.7,-.013)],col,.5)
    for x in [-4.77,-4.37,3.61,4.66]:
        a=v(hull(x,1,-.02));s+=circ(*a,3.3,'#654c40')+circ(a[0],a[1]-.3,2.05,'#df9c70')
    # Fixed handline on the fore quarter; two deliberately slack spans under gravity.
    for x0,x1 in [(3.53,4.09),(4.09,4.70),(4.70,5.10),(-5.10,-4.65),(-4.65,-4.14)]:
        a=[]
        for t in ran(0,1,16):
            x=x0+(x1-x0)*t;p=hull(x,8,-.06);a.append((p[0],p[1],p[2]-.07*4*t*(1-t)))
        s+=tr(v,a,'#513f37',2.4)+tr(v,a,'#c4ae8b',.95)
    return s
def interior_wall(v):
    s='';w=-.83
    # Ribbed interior liner, copper conduit and stowed equipment stay behind seats and passenger.
    for x in [-3.94,-3.02,-2.58,-1.69,-.67,.52,1.59,2.05,2.71,3.17]:
        s+=tr(v,[(x,w,-.04),(x,w,1.92)],'#b47a49',.94)
    for z in [.39,1.39]:
        s+=tr(v,[(-3.98,w,z),(3.44,w,z)],'#c48b52',1.3)
    for x in [-1.35,-.14,1.07]:
        # protected small panes behind high backs
        def p(o,col):return port(v,[(x+xx,z) for xx,z in o],w+.04,col)
        out=[(-.37,1.40),(.36,1.40),(.37,1.55),(.29,1.63),(-.28,1.63),(-.37,1.56)]
        s+=p(out,'#95663e')
        s+=p([(-.30,1.43),(.30,1.43),(.30,1.54),(.25,1.58),(-.25,1.58),(-.30,1.54)],'#75918a')
    # Rolled immersion blanket and first aid case clipped in wet bay.
    s+=cub(v,-2.66,-.79,.72,.43,.20,.38,('#945631','#b96b42','#d89561'))
    s+=port(v,[(-2.60,.81),(-2.30,.81),(-2.30,1.03),(-2.60,1.03)],-.56,'#f1cb90')
    s+=tr(v,[(-2.52,-.54,.92),(-2.38,-.54,.92)],'#a75c42',2.4)+tr(v,[(-2.45,-.54,.85),(-2.45,-.54,.99)],'#a75c42',2.4)
    return s
def deck_marks(v):
    s=''
    # Raised grooves follow each tread to its nose. Aisle is kept clear.
    for j in range(4):
        x=-3.86+j*.28;z=-.08+.65-j*.16+.01
        for q in [-.45,-.23,.0,.23,.46]:
            s+=tr(v,[(x+.03,q,z),(x+.24,q,z)],'#b58856',1.0)
        s+=tr(v,[(x+.276,-.8,z),(x+.276,.61,z)],'#f6daa0',2.05)
    for x in [-2.29,-.65,1.14,2.86]:
        s+=tr(v,[(x,.62,-.074),(x,1.64,-.074)],'#c18554',1.0)
    for j in range(27):
        x=-2.45+j*.19
        s+=tr(v,[(x,1.32,-.07),(x+.075,1.32,-.07)],'#d39a63',.92)
    return s
def hull_symbols(v):
    # Shell stencil is secondary to the warm cut; the bridge repeats its actual station name.
    return plabel(v,hull(3.40,34,-.025),'P–7',12,'#ffe4ae',.6)
def cabin_finish(v):
    s=''
    # Hatch weatherstrip and a dogged sill meet the highest stair.
    hx=-3.46;w=-.81
    s+=tr(v,[(hx-.32,w,.60),(hx-.32,w,1.68),(hx-.23,w,1.78),(hx+.25,w,1.78)],'#82a09a',1.25)
    s+=tr(v,[(hx-.30,w,.57),(hx+.32,w,.57)],'#d9b174',2.2)
    # Wheel: open black rim with three spokes and solid hub. Console carries a compact scope and throttle quadrant.
    at=v((2.82,.0,.84));xx,yy=at
    s+=f'<ellipse cx="{xx}" cy="{yy}" rx="9.4" ry="7.3" fill="none" stroke="#293c3b" stroke-width="2.7" transform="rotate(-21 {xx} {yy})"/>'
    for t in [0,2.15,4.3]:s+=line([(xx,yy),(xx+7.6*cos(t),yy+6.1*sin(t))],'#354844',1.45)
    s+=circ(xx,yy,2.55,'#d3bc83')
    for j in range(3):
        z=.84+.067*j
        s+=tr(v,[(2.37,-.19-.056*j,z),(2.43,-.19-.056*j,z+.025),(2.50,-.19-.056*j,z-.005),(2.56,-.19-.056*j,z+.047),(2.66,-.19-.056*j,z+.02)],'#4d7f76',.90)
    for j in range(4):s+=circ(*v((2.86+j*.056,-.35,1.01)),1.25,'#eac283' if j%2 else '#90af91')
    s+=tr(v,[(3.02,-.06,.80),(3.04,-.04,.92)],'#47504a',2.5)+circ(*v((3.04,-.04,.92)),2.55,'#673a30')
    for x in [2.34,2.68,3.04]:
        s+=tr(v,[(x,-.10,.08),(x,-.10,.60)],'#825438',1)
    for j in range(4):s+=tr(v,[(2.43,-.10,.41-j*.06),(2.75,-.10,.41-j*.06)],'#785540',1.7)
    # Shielded cabin luminaires are attached inside the near roof, illuminating the wall below.
    for x in [-2.60,-.68,1.25,2.66]:
        z=hull(x,65)[2]-.20
        a=(x-.24,1.05,z);b=(x+.24,1.05,z)
        s+=tr(v,[a,b],'#755436',4.8)+tr(v,[(a[0],1.09,z-.012),(b[0],1.09,z-.012)],P['lamp'],2.7)
    return s
def sky_label():
    return label(44,53,'Polar lifeboat',26,'#d9ded1',-.55)+label(46,72,'LONGITUDINAL CUTAWAY',8.5,'#bfd0c6',1.45)
def grain():
    # Fine printed stipple is generated by seed; unequal dots keep the broader silhouette quiet.
    r=random.Random(327)
    bits=[]
    for _ in range(550):
        x,y=r.uniform(0,92),r.uniform(0,89);rr=r.uniform(.14,.54)
        bits.append(circ(x,y,rr,'#ebd9ba' if r.random()<.5 else '#172b32'))
    return '<defs><pattern id="impression" width="92" height="89" patternUnits="userSpaceOnUse">'+''.join(bits)+'</pattern></defs><rect width="1100" height="619" fill="url(#impression)" opacity=".23"/>'
def stairway(v):
    s=''
    # Hatch sill and platform share the complete far edge. Its oblique front
    # edge is the start of the four-step flight. All steps use this same edge.
    deck=-.08;top=.56;run=(.305,.18);cross=(-.37,.70)
    far=(-3.045,-.34);near=(far[0]+cross[0],far[1]+cross[1])
    shape=[(-3.86,-.845),(-3.09,-.845),far,near,(-3.86,.36)]
    s+=plane(v,[(x,y,top) for x,y in shape],'#f6c785','#805b39',1.05)
    s+=tr(v,[(-3.81,-.83,top+.012),(-3.11,-.83,top+.012)],'#f9e1a0',2.3)
    # Painted inner skin of the shallow platform and an open, sawtooth steel stringer.
    s+=plane(v,[(shape[-1][0],shape[-1][1],top),(near[0],near[1],top),(near[0],near[1],top-.105),(shape[-1][0],shape[-1][1],top-.105)],'#946442')
    def edge(i,base):return (base[0]+i*run[0],base[1]+i*run[1])
    def at(p,z):return(p[0],p[1],z)
    endfar,endnear=(edge(4,q) for q in (far,near))
    landing=[endfar,endnear,(endnear[0]+.40,endnear[1]+.18),(endfar[0]+.40,endfar[1]+.18)]
    s+=plane(v,[at(p,deck+.005) for p in landing],'#e5ac6d','#b17e4e',.7)
    for j in range(4):
        gap=(j+1)/5
        a=(endnear[0]*(1-gap)+endfar[0]*gap,endnear[1]*(1-gap)+endfar[1]*gap)
        s+=tr(v,[at((a[0]+.05,a[1]+.04),deck+.008),at((a[0]+.31,a[1]+.14),deck+.008)],'#c08953',.85)
    # Front portion is a narrow shaped structural beam instead of solid deep boxes.
    ns=[]
    for i in range(4):
        z=top-(i+1)*.143;ns += [at(edge(i,near),z),at(edge(i+1,near),z)]
    s+=plane(v,ns+[(ns[-1][0],ns[-1][1],deck),(near[0],near[1],top-.21)],'#755741','#735138',.85)
    for i in range(4):
        a,b=edge(i,far),edge(i,near);c,d=edge(i+1,far),edge(i+1,near);z=top-(i+1)*.143
        s+=plane(v,[at(a,z+.143),at(b,z+.143),at(b,z),at(a,z)],'#956842','#76553c',.9)
        s+=plane(v,[at(a,z),at(c,z),at(d,z),at(b,z)],'#f3bd7c','#946f4e',.85)
        # cross-grooves deliberately run parallel to each nose and stay on its plane
        for g in (.45,.71):
            aa=(a[0]+g*run[0]+cross[0]*.13,a[1]+g*run[1]+cross[1]*.13)
            bb=(b[0]+g*run[0]-cross[0]*.13,b[1]+g*run[1]-cross[1]*.13)
            s+=tr(v,[at(aa,z+.008),at(bb,z+.008)],'#be925f',.76)
        s+=tr(v,[at(c,z+.012),at(d,z+.012)],'#ffdc9b',2.0)
    s+=plane(v,[at(endfar,top-4*.143),at(endnear,top-4*.143),at(endnear,deck),at(endfar,deck)],'#ac794e','#966744',.7)
    # The outer guard is rooted in the platform and the edge of the low landing.
    rail1=(-3.77,.31,top+.025);rail2=(endnear[0]+.18,endnear[1]+.07,deck+.03)
    r1=(rail1[0],rail1[1],top+.62);r2=(rail2[0],rail2[1],deck+.63);bend=(near[0]-.015,near[1]-.035,top+.62)
    rail=[rail1,r1,bend,r2,rail2]
    s+=tr(v,rail,'#694e34',3.9)+tr(v,[(x,y,z+.013) for x,y,z in rail],'#e5be7e',1.5)
    for x,y,z in [rail1,rail2]:
        a=v((x,y,z));s+=f'<ellipse cx="{a[0]}" cy="{a[1]}" rx="3.3" ry="1.7" fill="#815b3c"/>'
    return s
def lamplight(v):
    s='<defs><radialGradient id="warm-cast"><stop offset="0" stop-color="#ffe8ae" stop-opacity=".90"/><stop offset=".50" stop-color="#ffd182" stop-opacity=".50"/><stop offset="1" stop-color="#f6aa5f" stop-opacity="0"/></radialGradient></defs>'
    for x in [-2.60,-.68,1.25,2.66]:
        # The wall's elliptical footprint comes from intersecting an anisotropic
        # cone below a protected linear luminaire with its receiving plane.
        m=v((x,-.82,1.24));s+=f'<ellipse cx="{m[0]}" cy="{m[1]}" rx="56" ry="54" fill="url(#warm-cast)" transform="rotate(-10.5 {m[0]} {m[1]})"/>'
    return s
def helm_trim(v):
    s=plane(v,[(3.13,-.11,-.04),(3.26,-.42,-.04),(3.26,-.42,.76),(3.13,-.11,.76)],'#78543c','#6d503a',.65)
    q=v((2.81,-.045,.81));b=v((2.82,.0,.84));s+=line([q,b],'#263a3b',4.4)
    return s
