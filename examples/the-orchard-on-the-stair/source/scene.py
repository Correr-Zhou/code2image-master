"""Native geometry for The Orchard on the Stair. Units are proportional to a 960×540 cartoon."""
import math, random, pathlib, json
import numpy as np
from math import sin,cos,radians,atan2,sqrt
V=lambda *p:np.array(p,dtype=float)
def unit(v): return v/np.linalg.norm(v)
def ik(root,target,pole,length):
    a,b=length
    v=target-root; d=np.linalg.norm(v); axis=unit(v)
    perp=pole-root; perp=unit(perp-np.dot(perp,axis)*axis)
    reach=min(d,a+b-.0001); near=(a*a-b*b+reach*reach)/(2*reach)
    return [root,root+near*axis+sqrt(max(0,a*a-near*near))*perp,root+reach*axis]
CAMERAS=[(-26,11,1.04,-4,-3),(-12,5,1.04,-3,0),(2,2,1,0,0),(17,6,1.06,9,-2),(30,12,1.05,8,-5),(-3,15,.98,-3,-5)]
def color(c): return '#'+c.strip('#')
def mix(a,b,t):
    x=np.array(bytes.fromhex(a.lstrip('#')).hex() and list(bytes.fromhex(a.lstrip('#'))));y=np.array(list(bytes.fromhex(b.lstrip('#'))))
    return bytes(np.clip(np.rint(x*(1-t)+y*t),0,255).astype('uint8')).hex()
def pt(p):return ' '.join(f'{q:.3f}' for q in p[:2])
class Plate:
    def __init__(self,cam,direct=False,rev=False,formal=False):
        self.cam=cam;self.direct=direct;self.rev=rev;self.formal=formal;self.knee=False
        self.o=[];self.points={};self.meta={};self.r=random.Random(3634);self.scale=1
        self.o.append('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="540" viewBox="0 0 960 540">')
    def P(self,p):
        x,y,z=p
        if self.direct: return V(1084-x*1.14+(y-250)*.12, (y-250)*1.12+255)
        a,h,s,dx,dy=self.cam; a,h=radians(a),radians(h)
        xx=(x-480)*cos(a)+z*sin(a)
        zz=-(x-480)*sin(a)+z*cos(a)
        yy=(y-270)*cos(h)+zz*sin(h)
        out=V(480+xx*s+dx,270+yy*s+dy)
        if self.rev: out=(out-V(448,251))*1.09+V(448,254)
        return out
    def begin(self,t):self.o.append('<g '+t+'>')
    def end(self):self.o.append('</g>')
    def plane(self,z,id=''):
        o=self.P(V(0,0,z));u=self.P(V(1,0,z))-o;v=self.P(V(0,1,z))-o
        self.begin(f'id="{id}" transform="matrix({u[0]} {u[1]} {v[0]} {v[1]} {o[0]} {o[1]})"')
    def path(self,d,c,stroke=None,width=1,extra=''):
        self.o.append(f'<path d="{d}" fill="{color(c) if c else "none"}" '+(f'stroke="{color(stroke)}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" ' if stroke else '')+extra+'/>')
    def line(self,d,c,w):self.path(d,None,c,w)
    def ellipse(self,x,y,rx,ry,c):
        self.o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{color(c)}"/>')
    def poly(self,pts,c):self.path('M'+' L'.join(pt(p) for p in pts)+'Z',c)
    def loc(self,x,y,sx=1,sy=None,ang=0): self.begin(f'transform="translate({x:.3f} {y:.3f}) rotate({ang:.3f}) scale({sx:.4f} {sx if sy is None else sy:.4f})"')
    def fruit(self,x,y,s=1,col='bf6c37'):
        self.loc(x,y,s)
        self.path('M-2 -6 Q-6 -9 -9 -4 Q-13 2 -8 8 Q-5 13 0 11 Q6 13 10 6 Q13 -2 7 -5 Q3 -7 1 -5Z',col)
        if self.formal:
            self.path('M-6 -4 Q-10 -1 -8 4 Q-6 6 -3 3 Q-1 1 0 -3 Q-3 -6 -6 -4Z',mix(col,'f1c887',.46))
            self.path('M-7 7 Q-3 12 3 10 Q8 9 10 2 Q11 11 3 12 Q-4 13 -7 7Z',mix(col,'733d31',.5))
        self.line('M0 -4 Q0 -8 2 -11','66503a',1.2);self.end()
    def foliage(self,x,y,sc,front=False):
        r=self.r
        self.loc(x,y,sc);pal=['636c51','6f795b','818461','96916a','58664e']; 
        pts=[]
        for i in range(22):
            a=2*math.pi*i/22;rr=r.uniform(.84,1.13);pts.append((cos(a)*rr*45,sin(a)*rr*22))
        self.poly(pts,pal[0 if front else 1])
        for i in range(21 if self.formal else 7):
            a=r.uniform(0,6.28); rr=sqrt(r.random());px=rr*cos(a)*43;py=rr*sin(a)*20
            self.loc(px,py,r.uniform(.6,1.25),None,r.uniform(-65,60))
            self.path('M-10 1 Q-4 -6 6 -4 L13 -5 Q7 4 -3 5 Q-6 4 -10 1Z',r.choice(pal));self.end()
        self.end()
    def backdrop(self):
        self.path('M0 0H960V540H0Z','d7cba9');r=self.r
        self.plane(-75,'interlocking-hills')
        hshift=-42 if self.direct else (24 if self.rev else 0);self.loc(0,hshift)
        self.path('M-190 217 Q-20 193 91 201 Q169 209 243 175 Q305 143 355 158 Q414 177 497 128 Q549 100 616 130 Q670 161 736 122 Q790 92 829 114 Q909 144 1160 66 V650H-190Z','9faeaa')
        self.path('M-170 244 Q-34 236 67 228 Q170 245 254 216 Q332 196 413 209 Q499 222 565 175 Q631 133 685 153 Q761 181 836 141 Q914 102 1024 124 L1130 650 H-170Z','879b94')
        self.path('M-160 281 Q-22 202 80 208 Q170 220 212 234 Q267 251 323 221 Q370 196 412 206 Q461 219 507 238 Q556 251 612 227 Q700 187 750 192 Q802 204 877 180 Q976 145 1100 168 V630 H-160Z','a7a581')
        self.path('M-160 289 Q-30 224 82 230 Q169 245 223 260 Q308 293 398 245 Q428 232 480 247 Q541 265 621 255 Q748 238 805 200 Q837 176 891 188 Q987 202 1121 160 V665 H-160Z','beb28b')
        self.path('M-100 320 Q50 242 131 274 Q230 310 301 287 Q394 242 471 268 Q530 293 600 281 Q715 259 798 236 Q889 204 1055 222V590H-100Z','aba17a')
        if self.formal: self.distant()
        self.end();self.end()
        self.plane(-9,'earth-shelf')
        self.path('M-100 308 Q67 297 134 324 Q235 358 298 363 Q328 367 354 379 Q378 373 407 382 Q429 387 449 402 Q486 435 555 448 Q657 463 729 438 Q841 410 1074 368V650H-100Z','a8835e')
        self.path('M-100 326 Q74 309 154 344 Q257 389 328 386 Q377 376 411 390 Q436 403 456 422 Q411 413 379 408 Q319 403 268 419 Q180 450 99 423 Q6 392 -100 406Z','8f6953')
        self.path('M-100 444 Q47 403 112 430 Q172 456 252 446 Q330 434 389 430 Q456 424 507 452 Q590 479 687 453 Q829 414 1094 417 V650 H-100Z','b39469')
        self.path('M-100 493 Q32 459 164 475 Q293 498 420 463 Q502 440 568 467 Q663 509 740 477 Q812 449 1075 446V610H-100Z','a88a64')
        if self.formal:self.earth()
        self.end()
    def branch(self):
        self.plane(2,'bearing-tree');r=self.r
        self.path('M40 373 Q72 356 76 327 Q82 284 109 245 Q147 193 141 169 Q129 143 97 132 Q61 123 32 89 Q20 74 -6 80 L-16 62 Q20 61 46 83 Q79 113 103 115 Q121 117 151 139 Q146 114 126 96 Q109 75 110 42 L114 13 Q115 58 128 76 Q152 105 169 123 Q188 111 201 89 Q216 66 260 57 Q275 53 296 34 Q285 57 254 66 Q226 74 219 94 Q204 120 189 136 Q215 126 241 114 Q283 100 313 72 L324 65 Q304 94 275 105 Q221 133 202 153 Q183 177 166 216 Q149 257 125 285 Q97 317 102 334 Q108 350 130 360 Q110 360 97 355 Q94 362 110 374 Q90 371 80 365 Q64 376 40 373Z','605a45')
        self.path('M71 356 Q85 330 84 320 Q94 278 125 245 Q155 200 158 169 Q163 149 193 136 Q176 160 172 177 Q154 232 133 258 Q95 304 94 328 Q95 344 71 356Z','897659')
        self.path('M131 154 Q90 136 65 130 Q16 121 -18 95 L-26 85 Q22 113 58 120 Q87 128 124 137Z','6b6249')
        for x,y,sc in [(-4,87,1.6),(41,81,1.1),(58,119,.7),(91,67,1.1),(113,29,1.05),(142,52,.83),(171,26,1.42),(209,72,1),(250,48,.95),(282,24,1.02),(330,36,1.12),(361,23,.72),(292,79,.55),(-8,127,.92)]:
            self.foliage(x,y,sc,True)
        for x,y,s in [(298,65,.59),(340,45,.63),(254,75,.6),(206,84,.48),(93,91,.75),(126,48,.55),(48,104,.62),(13,126,.55),(159,40,.59)]:
            self.line(f'M{x-4} {y-13}Q{x+1} {y-9} {x} {y-4}','655a43',1);self.fruit(x,y,s,'b98a4c')
        self.end()
    def make_pose(self):
        # scene xyz: right, down, toward the spectator; limb lengths in study units
        alt=self.direct
        self.fruit3=V(482 if not alt else 490,234 if not alt else 220,13)
        self.branch3=V(313,76,2)
        self.basket3=V((673 if self.rev else 668) if not alt else 651,(353 if self.rev else 345) if not alt else 330,10)
        def solve(prefix,xyz,length,targets,poles):
            for i,root in enumerate(xyz):
                k=prefix+str(i)
                self.points[k]=ik(root,targets[i],poles[i],length)
        solve('ha',[V(370,147,-9),V(401,150,8)],(56,53),[self.branch3+V(2,12,0),self.fruit3+V(-13,-14,0)],[V(324,157,-7),V(413,243,20)])
        solve('hl',[V(355,245,-10),V(350,244,8)],(75,72),[V(394,371,-7),V(332,378,8)],[V(418,311,-28),V(332,325,19)])
        dx=-8 if alt else 0;dy=-13 if alt else 0
        self.loff=V(dx,dy,0)
        solve('la',[V(600,273,-5)+self.loff,V(580,265,10)+self.loff],(52,51),[self.basket3+V(-1,-7,0),self.fruit3+V(19,12,0)],[V(637,290,-20),V(549,325,23)])
        solve('ll',[V(625,354,-8)+self.loff,V(612,352,9)+self.loff],(77,69),[V(644 if self.knee else (634 if self.rev else 669),464,-7)+self.loff,V(541,466,10)+self.loff],[V(579,407,-16) if self.knee else V(673,391,-32),V(534,375,21)])
        self.meta['ik']={k:[v.tolist() for v in vs] for k,vs in self.points.items()}
        self.meta['support']={'upper_mass_x':369,'upper_foot_interval':[320,415],'lower_mass_x':600+dx,'lower_stone_and_foot_interval':[526+dx,690+dx]}
    def shape_on_axis(self,a,b,cmds):
        u=b-a; n=V(-u[1],u[0])/np.linalg.norm(u);d=[]
        for cmd,vals in cmds:
            d.append(cmd+' '.join(pt(a+u*t+n*q) for t,q in vals))
        return ' '.join(d)
    def limb(self,k,cloth,skin,leg=False):
        a,b,c=[self.P(x) for x in self.points[k]]
        fx=self.cam[2] if not self.direct else .94; side=-1 if self.direct else 1
        def stroke_part(A,B,r1,r2,clr):
            u=(B-A);n=unit(V(-u[1],u[0])); light=unit(V(-.58,-.77));lit=np.dot(n,light)
            def D(seq):return self.shape_on_axis(A,B,[(cmd,[(t,q*fx) for t,q in vals]) for cmd,vals in seq])
            edge=D([('M',[(0,-r1)]),('C',[(.26,-r1*1.2),(.6,-r2*1.4),(1,-r2)]),('Q',[(1.1,0),(1,r2)]),('C',[(.62,r2*1.35),(.2,r1*1.16),(0,r1)]),('Q',[(-.16,0),(0,-r1)]),('Z',[])])
            self.path(edge,clr)
            if self.formal:
                sign=1 if lit<0 else -1
                d=D([('M',[(.02,sign*r1*.90)]),('Q',[(.32,sign*r1*1.1),(.61,sign*r2*.84)]),('T',[(1.01,sign*r2*.55)]),('L',[(.99,sign*r2)]),('Q',[(.60,sign*r2*1.44),(.02,sign*r1*.9)]),('Z',[])])
                self.path(d,mix(clr,'674d42',.30))
        # Longer tapered muscle over joint, joined by a clothed upper volume.
        stroke_part(b,c,12 if leg else 9,7.4 if leg else 5.5,skin)
        stroke_part(a,b,17.5 if leg else 13.7,11.6 if leg else 9.8,cloth)
        if not leg:
            # Six-centimetre turnback keeps the elbow under the sleeve opening.
            e=b+(c-b)*.12;stroke_part(b-(b-a)*.13,e,10.6,10.1,mix(cloth,'f2d7ac',.27))
        return a,b,c
    def head(self,x,y,s,flip,tilt,which):
        self.loc(x,y,flip*s,s,tilt*flip);self.path('M-13 -1 L-2 -5 Q0 4 7 9 L8 23 Q-2 32 -19 18 L-16 7Z','ac7656')
        self.path('M-19 -18 Q-18 -34 -3 -36 Q12 -38 18 -26 Q22 -20 20 -12 L25 -4 Q26 -1 21 0 L20 4 Q22 6 19 7 L18 11 Q17 18 10 19 Q0 18 -7 12 Q-19 4 -19 -18Z','c7936b')
        if self.formal:self.face_detail(which)
        self.path('M-20 -3 Q-29 -13 -21 -29 Q-17 -39 -4 -40 Q13 -41 19 -29 Q15 -27 13 -22 Q6 -25 0 -18 L-3 -11 Q-10 -15 -12 -6 L-13 3Z','5f5143')
        if which=='upper':
            self.path('M-24 -16 Q-25 -36 -7 -41 Q6 -43 16 -34 Q21 -31 22 -26 Q10 -32 -1 -27 Q-15 -22 -20 -9Z','bda483')
            self.path('M-23 -19 Q-32 -12 -27 -1 Q-23 8 -32 20 Q-19 16 -16 3 L-17 -11Z','ad8c70')
        else:
            self.path('M-22 -18 Q-29 -30 -12 -39 Q4 -47 19 -32 L21 -28 Q2 -34 -18 -13Z','b47a57')
            self.path('M-22 -18 Q-30 -12 -28 -2 L-19 5 Q-19 -6 -13 -15Z','926043')
        self.end()
    def foot(self,p,side,col):
        x,y=self.P(p);self.loc(x,y,side*(-1 if self.direct else 1),1)
        self.path('M-7 -5 Q-4 -8 4 -5 L7 0 Q9 3 17 6 Q22 8 21 11 Q9 13 1 11 L-11 10 Q-13 7 -7 -5Z',col);self.end()
    def draw_bodies(self):
        pass
    def render(self):
        self.make_pose();self.backdrop();self.branch();self.draw_bodies();return '\n'.join(self.o+['</svg>'])
