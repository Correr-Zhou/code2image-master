"""Cutaway and water construction for the selected projection."""
from draw import *
from fittings import two_link
def ribbon(v,a,b,fill):return plane(v,a+b[::-1],fill)
def curve(ps):
    """Smooth open Catmull-Rom line projected in 2D."""
    if len(ps)<3:return 'M'+' L'.join(xy(p) for p in ps)
    d='M'+xy(ps[0])
    for i in range(len(ps)-1):
        a,b,c,e=ps[max(0,i-1)],ps[i],ps[i+1],ps[min(len(ps)-1,i+2)]
        d+=' C'+xy(tuple(b[k]+(c[k]-a[k])/6 for k in (0,1)))+' '+xy(tuple(c[k]-(e[k]-b[k])/6 for k in (0,1)))+' '+xy(c)
    return d
def cast_wave(x):
    knots=[(-100,325),(-22,322),(36,344),(93,382),(160,418),(231,442),(318,451),(515,440),(665,420),(793,394),(875,371),(941,325),(1032,252),(1115,223),(1220,248)]
    for i in range(len(knots)-1):
        b,c=knots[i:i+2]
        if x<=c[0]:
            a=knots[max(0,i-1)];e=knots[min(len(knots)-1,i+2)];t=(x-b[0])/(c[0]-b[0]);dx=c[0]-b[0]
            m1=(c[1]-a[1])/(c[0]-a[0])*dx;m2=(e[1]-b[1])/(e[0]-b[0])*dx
            return (2*t**3-3*t*t+1)*b[1]+(t**3-2*t*t+t)*m1+(-2*t**3+3*t*t)*c[1]+(t**3-t*t)*m2
    return 240
def ocean_surface(detail):
    r=random.Random(P['ocean_seed'])
    def wl(x):return cast_wave(x)+2.8*sin(x*.073)+1.6*sin(x*.181)+.9*sin(x*.533)
    rim=[(x,wl(x)) for x in ran(-6,1106,550)]
    s=poly(rim+[(1110,625),(-8,625)],'url(#sea)')
    # Interleave a steep dark swell face with its neighboring trough.
    for j,(off,col) in enumerate([(11,'#3d6876'),(33,'#2a5364'),(73,'#1d4155'),(125,'#14364b'),(177,'#102c40')]):
        a=[(x,cast_wave(x)+off+(13+off*.08)*sin(x/125+j*.55)+7*sin(x/58+j*.7)) for x in ran(-10,1110,120)]
        s+=poly(a+[(1110,625),(-10,625)],col)
    for i in range(220 if detail else 40):
        x=r.uniform(-80,1100);off=r.uniform(12,225);ln=r.uniform(9,128);di=r.uniform(-.14,.14);phase=r.uniform(0,pi*2); mag=r.uniform(2,5)+off*.018
        def yy(xx):return cast_wave(xx)+off+mag*sin(xx/44+phase)+(xx-x)*di
        a=[(xx,yy(xx)) for xx in ran(x,x+ln,9)]
        if i%5:s+=path(curve(a),'none',mix('#234a5a','#afccc6',r.uniform(.04,.40)),r.uniform(.6,1.65))
        else:s+=poly(a+[(xx,yy(xx)+3.1*sin((xx-x)/ln*pi)) for xx in ran(x+ln,x,9)],'#346072')
    for x0,x1 in [(-10,166),(142,257),(862,944),(956,1117)]:
        a=[(x,wl(x)+.3) for x in ran(x0,x1,int((x1-x0)/2.5))]
        s+=line(a,'#b9d7cf',2.2)
    return s
def aperture(v):
    left,right,lo,hi=-4.,3.28,-25,65
    ct=[hull(x,lo) for x in ran(left,right,30)]+[hull(right,u) for u in ran(lo,hi,28)]+[hull(x,hi) for x in ran(right,left,30)]+[hull(left,u) for u in ran(hi,lo,28)]
    return ct
def section(v,detail):
    ct=aperture(v);inner=[(x*.975,y-.17,z+(.48-z)*.114) for x,y,z in ct]
    s=''
    for i,p in enumerate(ct):
        q=ct[(i+1)%len(ct)];j=(i+1)%len(ct);col=mix('#e6af68',P['section'],.92 if i<31 else .63)
        s+=plane(v,[p,q,inner[j],inner[i]],col,col,.3)
    s+=tr(v,ct+[ct[0]],'#643d30',1.6)+tr(v,inner+[inner[0]],'#664329',1.15)
    if detail:
        for i in range(len(ct)):
            g=(i+1)%len(ct)
            for t in (.17,.55,.88):
                a=tuple(ct[i][k]*(1-t)+ct[g][k]*t for k in range(3));b=tuple(inner[i][k]*(1-t)+inner[g][k]*t for k in range(3))
                c=tuple(a[k]*.76+b[k]*.24 for k in range(3));d=tuple(a[k]*.25+b[k]*.75 for k in range(3));p,q=v(c),v(d)
                s+=line([p,(q[0]+2.1,q[1])],'#b58a54',.72)
    return s
def port(v,outline,y,fill,edge='none',sw=0):return plane(v,[(x,y,z) for x,z in outline],fill,edge,sw)
def seat(v,x,detail,occupied=False):
    """Molded seat shells and their deck-mounted pedestals, all in the common cabin coordinates."""
    s=cub(v,x-.24,-.29,-.08,.49,.55,.12,('#5e4630','#9b744d','#b79363'))
    s+=cub(v,x-.11,-.11,.015,.23,.22,.40,('#493f33','#635341','#907757'))
    # back is rolled toward the rear, pan projects toward the clear aisle
    s+=plane(v,[(x-.36,-.39,.48),(x+.36,-.39,.48),(x+.32,-.56,1.27),(x+.23,-.57,1.34),(x-.25,-.57,1.34),(x-.35,-.54,1.21)],'#2e4544','#31413a',1.5)
    s+=plane(v,[(x-.31,-.36,.55),(x+.30,-.36,.55),(x+.26,-.52,1.24),(x+.18,-.53,1.28),(x-.20,-.53,1.28),(x-.29,-.50,1.17)],'#54766b')
    s+=plane(v,[(x-.35,-.38,.45),(x+.35,-.38,.45),(x+.40,.31,.41),(x+.28,.47,.39),(x-.30,.47,.39),(x-.40,.31,.41)],'#2e4843','#435046',1.6)
    s+=plane(v,[(x-.30,-.34,.48),(x+.29,-.34,.48),(x+.34,.25,.46),(x+.27,.39,.46),(x-.26,.39,.46),(x-.34,.25,.46)],'#6b8b77')
    if detail:
        for t in [.70,.81,.92]:
            s+=tr(v,[(x-.20,-.42,t),(x+.20,-.42,t)],'#719382',1.15)
        if not occupied:
            s+=tr(v,[(x-.24,-.49,1.22),(x-.03,-.37,.65),(x+.23,-.28,.51)],'#334a40',3.0)
    return s
def passenger(v,x,detail):
    # Facing halfway to the boarding end. The leg and arm targets are on the
    # footwell and in the lap, the pelvis rests directly on the molded pan.
    root=(x,-.12,.51)
    def transf(p):
        dx,dy,z=p;return(x+dx*.77-dy*.64,-.12+dx*.64+dy*.77,.51+z)
    def px(p):return v(transf(p))
    def link(a,k,b,r1,r2,r3,c1,c2):
        def seg(a,b,r,rr,c):
            p,q=px(a),px(b);dx,dy=q[0]-p[0],q[1]-p[1];ll=math.hypot(dx,dy);nx,ny=-dy/ll,dx/ll
            return poly([(p[0]+nx*r,p[1]+ny*r),(q[0]+nx*rr,q[1]+ny*rr),(q[0]-nx*rr,q[1]-ny*rr),(p[0]-nx*r,p[1]-ny*r)],c)
        return seg(a,k,r1,r2,c1)+circ(*px(k),r2,c1)+seg(k,b,r2,r3,c2)
    def skin(pts,c):return poly([px(p) for p in pts],c)
    s=''
    for side,color in [(-1,'#213b43'),(1,'#344c55')]:
        a=(side*.106,0,0);b=(side*.21,.47,-.52);k=two_link(a,b,(side*.34,1.2,.3),(.44,.445))
        s+=link(a,k,b,7.7,6.4,3.9,color,color)
        p,q=px(b),px((b[0],b[1]+.19,b[2]-.02))
        if detail:
            xx,yy=p;qx,qy=q
            s+=path(f'M{xx-4.5} {yy-6}L{xx+4} {yy-4}L{xx+4.7} {yy+2}Q{qx+3} {qy+4.6} {qx-4.8} {qy+4.6}Q{qx-6.2} {qy+1.5} {qx-3} {qy-1.3}L{xx-4.6} {yy-1}Z','#253740')
            s+=line([(qx-4.4,qy+3.7),(qx+2.8,qy+3.2)],'#647170',1)
        else:s+=line([p,q],'#25353b',6)
    s+=skin([(-.15,-.04,-.015),(-.19,-.08,.35),(-.16,-.07,.51),(.0,-.07,.56),(.17,-.07,.52),(.21,-.03,.39),(.15,.07,.055)],'#c95b38')
    h=px((0,-.05,.665));xx,yy=h
    if detail:
        s+=skin([(-.14,-.04,.45),(-.15,-.05,.565),(-.065,-.04,.62),(.13,-.04,.59),(.18,-.03,.51),(.10,-.02,.46)],'#92513b')
        s+=skin([(-.08,-.055,.56),(-.068,-.055,.655),(.073,-.055,.655),(.09,-.055,.54)],'#bd8865')
    s+=path(f'M{xx-7.3} {yy-6}q-2 10 2 15q7 4 13 -3l1 -12Z','#dead82')
    s+=path(f'M{xx-8} {yy+1}q-3 -15 9 -14q10 2 8 15q-9 -4 -17 -1Z','#2c454c')
    for side in [-1,1]:
        a=(side*.17,-.04,.48);b=(side*.08,.30,.17);k=two_link(a,b,(side*.6,.19,.02),(.30,.32))
        s+=link(a,k,b,5.7,5.5,3.5,'#e38644' if side==1 else '#a04d37','#d87742')
        gx,gy=px(b)
        if detail:
            s+=path(f'M{gx-3.1} {gy-3}q3.2 -1.5 5.5 .2l1.2 2.3q2 2 -1 3.6q-3.5 1.7 -6 -.9Z','#c8ad79')
        else:s+=circ(gx,gy,3.25,'#dca77c')
    if detail:
        s+=skin([(-.13,-.065,.51),(-.045,-.04,.53),(.13,.07,.055),(.06,.07,.045)],'#4c4b43')
        s+=path(f'M{xx-8} {yy-3}q7 -3 17 1','none','#a8a490',1.15)
        s+=circ(xx-4.7,yy+3,.85,'#403631')
        s+=path(f'M{xx-6.5} {yy+3}l-1.9 3.4l2 .4','none','#996c50',.71)
        s+=line([(xx-3.8,yy+7),(xx-1.6,yy+7)],'#955e4c',.65)
        s+=path(f'M{xx-6.5} {yy-7.1}q5 -4 11.5 -2.4','none','#60746d',.8)
        s+=skin([(.055,.03,.42),(.15,.04,.43),(.16,.04,.34),(.066,.035,.33)],'#edbb71')
    return s
def compartment(v,detail):
    wall=-.90;deck=-.08;left=-4.05;right=3.55
    s=plane(v,[(left,wall,deck),(right,wall,deck),(right,wall,2.20),(left,wall,2.20)],'url(#wall)')
    s+=plane(v,[(left,wall,deck),(right,wall,deck),(right,1.78,deck),(left,1.78,deck)],'url(#floor)')
    if detail:
        from finish import interior_wall,lamplight
        # The inner face of the double bottom stops the ocean from showing below the aisle.
        s+=plane(v,[(left,1.73,deck),(right,1.73,deck),(right,1.73,-.60),(left,1.73,-.60)],'#986b49')
        s+=tr(v,[(left,1.74,deck-.03),(right,1.74,deck-.03)],'#d29a65',1.6)
        s+=lamplight(v)+interior_wall(v)
    # Projection of seat undersides away from overhead lamps to the shared floor.
    for x in [-1.18,-.14,1.02]:
        lamp=(x-.38,-.59,1.83)
        pts=[(x-.33,-.38,.42),(x+.33,-.38,.42),(x+.34,.35,.42),(x-.34,.35,.42)]
        sha=[]
        for px,py,pz in pts:
            q=(deck-lamp[2])/(pz-lamp[2]);sha.append((lamp[0]+q*(px-lamp[0]),lamp[1]+q*(py-lamp[1]),deck))
        s+=plane(v,sha,'#bb7c48')
    # Taller dark portal and coaming land directly onto four stair noses.
    hx=-3.46
    def door(w,l,h,c):
        return port(v,[(hx-w,l),(hx+w,l),(hx+w,h-.13),(hx+w-.14,h),(hx-w+.13,h),(hx-w,h-.13)],wall+.05,c)
    s+=door(.45,.46,1.98,'#745438')+door(.36,.51,1.89,'#244753')
    if not detail:
        for j in range(4):
            s+=cub(v,-3.86+j*.28,wall+.01,deck,.29,1.60,.65-j*.16,('#874d31','#a87548','#ffd08c'))
        s+=tr(v,[(-3.83,.41,.62),(-3.83,.41,1.32),(-3.56,.41,1.32),(-2.70,.41,.81),(-2.70,.41,-.04)],'#664b36',3.3)
    # Divider separates boarding from habitation while leaving the near aisle open.
    for x in [-2.08,1.84]:
        s+=cub(v,x,wall,deck,.15,.50,2.13,('#70452e','#a8683d','#e9ad6b'))
        s+=cub(v,x,wall,1.81,.15,1.02,.23,('#70452e','#955731','#b97d48'))
    if detail:
        from finish import stairway
        s+=stairway(v)
    for x in [-1.18,-.14,1.02]:s+=seat(v,x,detail,x==-.14)
    s+=passenger(v,-.13,detail)
    # Helm compartment: console inclined toward the aisle, distinct from seat row.
    s+=cub(v,2.25,-.72,deck,.88,.58,.78,('#6b4633','#915e40','#d4a369'))
    s+=plane(v,[(2.16,-.07,.78),(3.19,-.07,.78),(3.15,-.49,1.16),(2.20,-.49,1.16)],'#385350','#263f42',2)
    s+=plane(v,[(2.30,-.12,.81),(2.76,-.12,.81),(2.76,-.40,1.06),(2.30,-.40,1.06)],'#93c4ac')
    if detail:
        from finish import cabin_finish,helm_trim
        s+=helm_trim(v)+cabin_finish(v)
    return s
