"""Window glass, street in the downpour, and the stacked bank of machines."""
import random,math
import numpy as np
from geometry import shape,ellipse,arc,V
from scene import FLOOR, floor

def outside(g):
    g.reset()
    g.rect(-1250,-860,3450,1710,'e2d9bd',530,stock=4)
    g.rect(426,-650,1670,1250,'7f9aa4',482,stock=1)
    def p(d,c,**k):g.poly(d,c,476,**k)
    # A distant block of shop roofs and the wet pavement show through the rainy glass.
    p('M 428 158 L 472 157 471 107 526 105 529 91 558 91 559 108 643 107 644 186 698 184 699 65 767 65 771 57 795 56 795 66 842 64 842 154 907 155 907 100 1055 101 1058 170 1224 164 1235 -13 1360 -16 1365 133 1620 134 1622 480 427 475 Z','8ea3a9',edge='worn',stock=3)
    if g.complete:
        rng=random.Random(122)
        for j in range(45):
            x=445+j%15*57;y=126+j//15*37
            if j%4!=1 and y>112 and (x<642 or 705<x<840 or 912<x<1055 or x>1230):
                g.rect(x,y,rng.randint(12,23),rng.randint(15,23),'80969e',475,grain=.8)
        p('M 946 279 L 1240 248 1370 260 1367 273 949 299 Z','6f8c98',edge='tear')
        for x in [964,1043,1114,1200,1278]:p([(x,291),(x+9,291),(x+13,397),(x+6,397)],'8ba0a6')
        p('M 432 449 L 693 441 857 446 1119 423 1328 434 1600 426 1599 520 429 519 Z','9fb0af',edge='tear')
        for i in range(29):
            x=rng.randrange(429,1465);y=rng.randrange(453,565);w=rng.randrange(9,94)
            p([(x,y),(x+w*.65,y-1.7),(x+w,y-1),(x+w*.92,y+2),(x+6,y+3)],rng.choice(['aebcb4','c0c7bc','9aacac']),edge='worn')
    g.rect(426,563,1610,35,'a0b0ae',473,edge='tear')
    rng=random.Random(674);n=int(g.params['rain_density']*(645 if g.complete else 190))
    # Keep the space immediately beneath the grip mostly quiet.
    for j in range(n):
        x=rng.uniform(430,1650);y=rng.uniform(-240,564);l=rng.triangular(4,76,18)
        if 492<x<782 and 266<y<419 and j%9:continue
        a=l*rng.uniform(.28,.40);w=rng.uniform(.5,2.35)
        g.poly([(x,y),(x+w,y-1),(x-a+w*.4,y+l),(x-a,y+l+2)],rng.choice(['a4b9bc','b4c6c5','c7d2ca','92aab2']),470,grain=.3)
    if g.complete:
        # Unequal runs on the near pane collect beads at their broken lower ends.
        for j in range(30):
            x=rng.randrange(434,1420);y=rng.randrange(-50,491);l=rng.randrange(17,85)
            if 490<x<783 and 240<y<429:continue
            g.poly([(x,y),(x+1.2,y+2),(x-.8,y+l*.32),(x+1.7,y+l*.59),(x-1,y+l),(x-2,y+l+1),(x,y+l*.62),(x-2,y+l*.33)],'b3c4c1',466)
            g.oval(x-1,y+l+1,1.5,2.7,'cbd1c6',465)
    for x in [425,920,1370]:
        g.rect(x,-640,15,1244,'516a73',456,edge='snip')
        g.rect(x+2,-640,3,1244,'aebdb7',455,edge='worn')
    g.rect(425,589,1650,12,'4c6871',454,edge='snip')
    g.rect(424,601,1645,6,'dedac2',450)

def machine(g,x,top,w,upper,index):
    z=238;sc=w/267;g.place(x,top,sc,sc)
    def p(d,c,**k):g.poly(d,c,z,**k)
    def rect(x,y,w,h,c,**k):g.rect(x,y,w,h,c,z,**k)
    def circ(x,y,rx,ry,c,**k):g.oval(x,y,rx,ry,c,z,**k)
    warm=['d3ceba','d9d2bd','c6c5b3']; steel=['b6c7c2','bcc9c0','afc2c1']
    body=(warm if upper else steel)[index%3]
    p('M 3 0 L 264 1 266 293 263 306 2 307 0 288 Z',body,edge='snip',lift=1.3,stock=4)
    p('M 4 2 L 262 2 262 52 3 51 Z','e1dcc6' if upper else 'd8ded0',edge='worn',lift=.7)
    p('M 5 52 L 261 53 260 56 4 55 Z','abb2a5')
    if g.complete:
        # Detergent drawer, inset grip, indicator panel and selector wheel.
        rect(12,12,69,28,'adb6aa',edge='snip')
        p('M 14 15 L 79 15 78 36 16 38 Z','d0d6c6',edge='worn')
        p('M 20 18 L 74 17 72 23 27 24 21 22 Z','798c8d')
        rect(151,14,43,19,'586e73',edge='snip')
        for m in range(3):rect(156+m*10,21,6,2,['a9baad','bcc5b2','a1b5ae'][m])
        circ(222,24,12,12,'849594',edge='snip');circ(221,23,8.8,9,'c4c8b7',lift=.8)
        p('M 219 23 L 225 15 228 17 222 25 Z','647e83')
        for k in range(7):
            a=k*.52+2.95;circ(222+17*math.cos(a),24+17*math.sin(a),1,1.2,'8e9b93')
        rect(98,19,17,3,'a0ada5');circ(131,22,3.3,3.3,'a5ad81')
    cx,cy=133,171
    for r,c in [(112,'afb3a3' if upper else '8ba1a2'),(108,'dfdcc6' if upper else 'd9dfd1'),(98,'a1ada6' if upper else '839ca2'),(89,'919f9e' if upper else '486877'),(83,'a8b3aa' if upper else '3b596b')]:
        circ(cx,cy,r,r,c,edge='snip',lift=.7 if r in [108,83] else 0,stock=3)
    def turn(d):
        v=shape(d); a=[-.44,.6,-1.04,.2][index%4]+(.35 if upper else 0)
        return v@np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])+[cx,cy]
    if upper:
        colors=['9eaea8','c4c8b8','b5c0b2','97a5a2','d1d0bb']
    else:
        colors=['567787','91abad','bec4b4','698b94','d3d3bb']
    p(turn('M -72 23 Q -69 50 -44 64 Q -14 91 30 72 Q 66 56 76 21 Q 54 42 36 40 L 19 28 Q -3 18 -17 31 Q -44 48 -72 23 Z'),colors[0],edge='tear',stock=1)
    p(turn('M -68 12 Q -75 -19 -53 -44 Q -28 -69 4 -63 L 21 -55 Q -9 -59 -26 -39 Q -44 -17 -60 -17 Z'),colors[1],edge='tear',stock=1)
    p(turn('M 51 -47 Q 74 -25 67 6 Q 62 26 40 36 L 47 18 40 11 49 -1 Q 58 -21 51 -47 Z'),colors[2],edge='tear',stock=4)
    if g.complete:
        p(turn('M -57 45 Q -34 61 -21 49 L -4 38 7 41 Q -9 69 -31 67 Z'),colors[1],edge='tear')
        p(turn('M -51 -22 Q -40 -48 -13 -52 Q -38 -37 -43 -18 Z'),colors[3],edge='worn')
        for k in range(3):
            p(turn(arc(0,0,71-k*4,71-k*4,1.45,2+.17*k,1.6)),colors[4])
        # Glass reflects the same tall window in narrow cut arcs.
        p(arc(cx,cy,82,82,3.35,4.71,3.5),'c2c6b7' if upper else 'a4b9b6',edge='worn')
        p(arc(cx,cy,103,103,1.69,3.03,3.3),'d7d4bc' if upper else 'c7d7cd',edge='tear')
        p('M 223 135 Q 240 142 242 156 L 239 185 Q 236 198 225 204 L 219 201 Q 229 174 218 145 Z','8e9993' if upper else '687f89',edge='snip',lift=1.2)
        p('M 230 147 Q 237 153 236 161 L 234 179 229 184 Q 232 167 227 155 Z','ced0ba')
        for k in range(5):
            rect(19+k*16,288,11,2,'909f98')
        rect(141,287,97,3,'a5b3a9')
    g.reset()
def room(g):
    outside(g);floor(g)
    for i,x in enumerate([-723,-427,-131,165]):
        g.rect(x,607,295,55,'788e8f',242,edge='snip')
        g.rect(x,612,295,14,'889c99',240,edge='worn')
        machine(g,x,270,296,False,i)
        machine(g,x,-75,296,True,i+1)
