"""Native parametric cutaway illustration. World units are metres."""
import math,random,json,sys,subprocess
from pathlib import Path
from xml.sax.saxutils import escape
from math import sin,cos,pi
ROOT=Path(__file__).resolve().parent
P=json.loads((ROOT/'parameters.json').read_text())
W,H=1100,618.75
def xy(p):return ' '.join(f'{v:.2f}' for v in p)
def poly(a,c,edge='none',sw=0):
    return '<polygon points="'+' '.join(xy(p) for p in a)+f'" fill="{c}" stroke="{edge}" stroke-width="{sw}" stroke-linejoin="round"/>'
def path(d,c='none',edge='none',sw=0,extra=''):
    return f'<path d="{d}" fill="{c}" stroke="{edge}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def line(a,c,w):
    if not a:return ''
    return path('M'+' L'.join(xy(p) for p in a),'none',c,w)
def circ(x,y,r,c):return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{c}"/>'
def mix(a,b,t):
    t=max(0,min(1,t))
    return '#'+''.join(f'{int(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}' for i in (1,3,5))
def grad(id,colors,horiz=False):
    return f'<linearGradient id="{id}" x2="{1 if horiz else 0}" y2="{0 if horiz else 1}" gradientUnits="objectBoundingBox">'+''.join(f'<stop offset="{o}" stop-color="{v}"/>' for o,v in colors)+'</linearGradient>'
def defs():
    return '<defs>'+grad('sky',[(0,'#0c2035'),(.5,'#284352'),(1,'#68868a')])+grad('ocean',[(0,'#416b77'),(.30,'#214a5c'),(1,'#0a263a')])+grad('wall',[(0,'#a76138'),(.28,'#f0af63'),(.68,'#dc9850'),(1,'#93502f')])+grad('floor',[(0,'#f5b575'),(1,'#aa613b')])+grad('sea',[(0,'#497884'),(.2,'#19485a'),(.8,'#102d42'),(1,'#112c40')])+ '</defs>'
def render(svg,target,width):
    file=Path(target).with_suffix('.svg')
    file.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 {W} {H}">'+defs()+svg+'</svg>')
    subprocess.run(['node',str(ROOT/'raster.cjs'),str(file),str(target),str(width)],check=True)
# A station describes x, half beam and vertical radius at that station; subdivisions interpolate.
ST=[(-5.55,.04,.16),(-5.35,.67,.77),(-4.95,1.24,1.32),(-4.35,1.62,1.65),(-3.6,1.80,1.85),(-2.5,1.87,1.94),(0,1.88,1.96),(1.9,1.84,1.91),(3.0,1.70,1.78),(3.7,1.48,1.56),(4.4,1.18,1.28),(5.08,.70,.85),(5.60,.02,.23)]
def radii(x):
    for (a,b,c),(d,e,f) in zip(ST,ST[1:]):
        if x<=d:
            t=(x-a)/(d-a);return b+(e-b)*t,c+(f-c)*t
    return ST[-1][1:]
def spow(v,n):return (1 if v>=0 else -1)*abs(v)**n
def hull(x,a,shrink=0):
    b,r=radii(x);t=math.radians(a)
    return (x,(b-shrink)*spow(cos(t),.78),.42+(r-shrink)*spow(sin(t),.90))
def ran(a,b,n):return [a+(b-a)*i/n for i in range(n+1)]
class View:
    def __init__(self,yaw,elev,rev=0):
        self.a=math.radians(yaw); self.e=math.radians(elev)
        self.t=math.radians(P['pitch_degrees']);self.s=80 if rev else 77
        self.off=(550,337 if rev else 337)
    def __call__(self,p):
        x,y,z=p
        xx=x*cos(self.a)-y*sin(self.a)
        yy=x*sin(self.a)+y*cos(self.a)
        zz=z*cos(self.e)-yy*sin(self.e)
        return (self.off[0]+self.s*(xx*cos(self.t)-zz*sin(self.t)),self.off[1]-self.s*(xx*sin(self.t)+zz*cos(self.t)))
def plane(v,a,c,edge='none',sw=0):return poly([v(p) for p in a],c,edge,sw)
def tr(v,a,c,w):return line([v(p) for p in a],c,w)
def cub(v,x,y,z,dx,dy,dz,colors):
    a=(x,y,z);b=(x+dx,y,z);c=(x+dx,y+dy,z);d=(x,y+dy,z)
    top=[(px,py,pz+dz) for px,py,pz in (a,b,c,d)]
    i=1 if v.a>=0 else 3;j=(i+1)%4
    return plane(v,[(a,b,c,d)[i],(a,b,c,d)[j],top[j],top[i]],colors[0])+plane(v,[d,c,top[2],top[3]],colors[1])+plane(v,top,colors[2])
def water(x):
    # A longer wave under the vessel has the same chord inclination as its hull.
    return 432-(x-550)*math.tan(math.radians(P['pitch_degrees']))+64*sin((x-550)/250.)**3+17*sin((x-550)/83.)**3
def sea_bg(rev,detail):
    s=path('M0 0H1100V619H0Z','url(#sky)')
    r=random.Random(P['ocean_seed'])
    for i in range(6 if detail else 2):
        y=154+i*12; co=mix('#304d5a','#456775',i/7)
        a=[(x,y+9*sin(x/85+i*.72)+11*sin(x/190-i)) for x in ran(0,1100,60)]
        s+=poly(a+[(1100,619),(0,619)],co)
    a=[(x,water(x)-56+14*sin(x/95)) for x in ran(-10,1110,140)]
    s+=poly(a+[(1110,624),(-10,624)],'url(#ocean)')
    for i in range(105 if detail else 28):
        x=r.uniform(-10,1090);y=water(x)-52+r.uniform(3,154); ln=r.uniform(8,85)
        a=[(x+j,y+(water(x+j)-water(x))*.7+1.6*sin(j/8)) for j in ran(0,ln,7)]
        s+=line(a,mix('#315563','#b6cebf',r.random()*.32),r.uniform(.5,1.8))
    return s
def front(v,detail):
    r=random.Random(P['ocean_seed']+12);s=''
    a=[(x,water(x)+4*sin(x*.15)+1.6*sin(x*.53)) for x in ran(-2,1102,450)]
    s+=poly(a+[(1102,624),(-2,624)],'url(#sea)')
    for i in range(220 if detail else 65):
        x=r.uniform(-80,1100);off=r.uniform(0,210)**1.07;ln=r.uniform(5,84);alpha=r.uniform(.1,.52)*(1-min(1,off/320))
        a=[(x+j,water(x+j)+off+2.3*sin((x+j)/12+off/4)) for j in ran(0,ln,14)]
        s+=line(a,mix('#173b4e','#a6c6c1',alpha),r.uniform(.55,1.55))
    return s
def shell(v,rev,detail):
    # Split the near envelope exactly at the four edges of the opening.
    left=-4.00 if rev else -3.85;right=3.28 if rev else 3.05
    lo=-25 if rev else -15;hi=65 if rev else 51
    xvals=sorted(set([p[0] for p in ST]+[left,right]));s=''
    ranges=[-90,-69,-43,lo,-6,14,31,hi,72,90]
    for x0,x1 in zip(xvals,xvals[1:]):
        for a,b in zip(ranges,ranges[1:]):
            if left-.001<=x0 and x1<=right+.001 and lo-.001<=a and b<=hi+.001:continue
            m=(a+b)/2
            def color(t):
                if t<-23:return mix('#122936','#36525a',(t+75)/52)
                if t< -5:return mix('#7d302b','#bc4d35',(t+22)/17)
                if t<53:return mix('#bf4933',P['shell'],(t+6)/59)
                return mix('#d8603e','#f8a36c',(t-53)/37)
            col=color(m); col=mix(col,'#624239',max(0,(x0-3.4)*.09))
            aa=ran(a,b,4);pts=[hull(x0,u) for u in aa]+[hull(x1,u) for u in reversed(aa)]
            s+=plane(v,pts,col,col,.5)
    # Far roof strip viewed above the crown.
    xs=sorted(set([p[0] for p in ST]+[left,right]))
    upper=[hull(x,90) for x in xs];outer=[hull(x,110) for x in reversed(xs)]
    s+=plane(v,upper+outer,'#f4a36e')
    # exposed solid thickness, not an outline on the cabin: each border joins two shells.
    contour=[hull(x,lo) for x in ran(left,right,32)]+[hull(right,u) for u in ran(lo,hi,25)]+[hull(x,hi) for x in ran(right,left,32)]+[hull(left,u) for u in ran(hi,lo,25)]
    inner=[(x+(0-x)*.007,y-.10,z+(.55-z)*.074) for x,y,z in contour]
    for j,(a,b) in enumerate(zip(contour,contour[1:]+contour[:1])):
        s+=plane(v,[a,b,inner[(j+1)%len(inner)],inner[j]],P['section'],P['section'],.25)
    s+=tr(v,contour+[contour[0]],'#59372c',1.15)+tr(v,inner+[inner[0]],'#653b2c',1.3)
    return s,(left,right,lo,hi)
def cabin(v,rev,detail):
    s=''; left=-4.18; right=3.60; floor=-.07; side=-.68
    s+=plane(v,[(left,side,floor),(right,side,floor),(right,side,2.18),(left,side,2.18)],'url(#wall)')
    s+=plane(v,[(left,side,floor),(right,side,floor),(right,1.76,floor),(left,1.76,floor)],'url(#floor)')
    s+=plane(v,[(left,side,2.18),(right,side,2.18),(right,1.35,1.94),(left,1.35,1.94)],'#8d4d30')
    # floor tread cast shadows are intersections of lamp rays with deck.
    lamp=(-.85,-.35,1.90)
    for x in [-1.03,.15,1.32,2.50]:
        aft=[(x-.33,-.56,.39),(x+.33,-.56,.39),(x+.33,.22,.39),(x-.33,.22,.39)]
        shadow=[]
        for px,py,pz in aft:
            q=(floor-lamp[2])/(pz-lamp[2]);shadow.append((lamp[0]+q*(px-lamp[0]),lamp[1]+q*(py-lamp[1]),floor))
        s+=plane(v,shadow,'#b17342')
    # Boat-side boarding hatch: built coaming and portal slightly raised above landing.
    hx=-3.32
    def wall(a,c):return plane(v,[(x,side+.04,z) for x,z in a],c)
    s+=wall([(hx-.47,.46),(hx+.47,.46),(hx+.47,1.84),(hx+.33,2.02),(hx-.29,2.02),(hx-.47,1.82)],'#5e473a')
    s+=wall([(hx-.35,.53),(hx+.35,.53),(hx+.35,1.80),(hx+.23,1.89),(hx-.23,1.89),(hx-.35,1.78)],'#2b4d55')
    for j in range(4):s+=cub(v,-3.76+j*.26,-.45,floor,.30,1.30,.55-j*.125,('#83452e','#a25f3a','#ffcd83'))
    s+=tr(v,[(-3.8,.77,.66),(-3.8,.77,1.35),(-3.48,.77,1.35),(-2.67,.77,.91),(-2.67,.77,.04)],'#e3ab64',3.0)
    # Near edge of a continuous aisle remains free from seating and storage.
    for x in [-1.55,-.40,.74,1.89,2.92]:
        s+=cub(v,x,-.62,floor,.70,.40,.42,('#693d31','#98603e','#ab7146'))
        s+=cub(v,x,-.61,.31,.68,.21,.73,('#344745','#415956','#638079'))
        s+=cub(v,x,-.4,.37,.68,.53,.16,('#31433f','#3c524a','#628078'))
    for x in [-1.70,.46,2.58]:
        s+=cub(v,x-.30,-.62,1.73,.60,.12,.075,('#904826','#bd713b',P['lamp']))
        s+=tr(v,[(x-.27,-.49,1.76),(x+.27,-.49,1.76)],P['lamp'],3)
    return s
def scene(yaw,elev,rev=0,detail=0,kind='study'):
    v=View(yaw,elev,rev)
    if detail:
        from finish import sky,mist
        s=sky()+mist(v)
    else:s=sea_bg(rev,detail)
    from fittings import additions
    left=-4.00 if rev else -3.85;right=3.28 if rev else 3.05
    lo=-25 if rev else -15;hi=65 if rev else 51
    aper=[v(hull(x,lo)) for x in ran(left,right,32)]+[v(hull(right,u)) for u in ran(lo,hi,25)]+[v(hull(x,hi)) for x in ran(right,left,32)]+[v(hull(left,u)) for u in ran(hi,lo,25)]
    s+='<defs><clipPath id="aperture">'+poly(aper,'white')+'</clipPath></defs>'
    from voyage import compartment,section,ocean_surface
    s+='<g clip-path="url(#aperture)">'+(compartment(v,detail) if rev else cabin(v,rev,detail)+additions(v,rev,detail))+'</g>'
    ss,bounds=shell(v,rev,detail);s+=ss
    if rev:s+=section(v,detail)
    if detail:
        from finish import dome,deck_gear,glisten,hull_symbols
        s+=glisten(v)+dome(v,True)+deck_gear(v,True)+hull_symbols(v)
    s+=ocean_surface(detail) if rev else front(v,detail)
    if detail:
        from finish import sea_marks,sky_label,grain
        s+=sea_marks()+sky_label()+grain()
    left,right,lo,hi=bounds
    aperture=[v(hull(x,hi)) for x in ran(left,right,30)]+[v(hull(x,lo)) for x in ran(right,left,30)]
    area=abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(aperture,aperture[1:]+aperture[:1]))/2)
    pt=[v(hull(x,t)) for x,_,_ in ST for t in range(-90,130,5)]
    measures={'yaw_degrees':yaw,'elevation_degrees':elev,'aperture_percent_of_frame':round(area/(W*H)*100,1),'hull_width_percent_of_frame':round((max(x for x,y in pt)-min(x for x,y in pt))/W*100,1),'projected_aisle_depth_px_at_1100_width':round(math.dist(v((0,.21,0)),v((0,1.50,0))),1)}
    return s,measures
if __name__=='__main__':
    output=sys.argv[1] if len(sys.argv)>1 else 'final.png'
    svg,_=scene(P['camera_yaw'],P['camera_elevation'],1,1)
    render(svg,output,P['width'])
