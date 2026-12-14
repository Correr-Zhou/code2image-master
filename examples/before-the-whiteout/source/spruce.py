"""Paint the whorls, apron and sparse snow catches of each exposed spruce."""
import math
import random
import numpy as np

# crown lean, width factor, height of open trunk, position of a lost upper whorl,
# side of the damaged or shaded bough. The trees keep their shared world anchors.
HABITS = [
    (.037,.70,.10,.50,-1), (-.035,.94,.10,.50,1), (.033,1.09,.09,.35,-1),
    (.022,.70,.11,.53,1), (-.042,1.06,.06,.70,-1), (-.061,.88,.09,.58,1),
    (.017,.92,.14,.47,1), (.061,.96,.12,.68,-1), (-.027,.80,.14,.35,1),
    (.031,.85,.14,.63,-1), (.012,.80,.10,.36,-1), (.02,.73,.14,.55,1)
]

def spruce(root, tip, identity):
    rng=random.Random(8351+177*identity)
    h=root[1]-tip[1]
    lean,spread,clear,loss,side_loss=HABITS[identity%len(HABITS)]
    dark=np.array([44.,62.,65.])
    middle=np.array([61.,77.,76.])
    if identity%4==1: dark+=3;middle+=2
    marks=[]
    def pt(t,x=0):
        dx=lean*math.sin(t*math.pi)+.010*math.sin(t*8.2+identity)*math.sin(math.pi*t)
        return (tip[0]+(root[0]-tip[0])*t+h*(dx+x),tip[1]+h*t)
    def dab(vertices, col):marks.append(([pt(t,u) for t,u in vertices],col))
    # Slender leader and glimpses of a warm trunk share the same irregular axis.
    dab([(0,0),(.18,-.006),(.48,-.008),(.92,-.014),(1,-.017),
         (1,.011),(.71,.007),(.27,.004)],(79,82,76))
    for t in [.46,.81,.94]:
        dab([(t,-.006),(t+.04,-.010),(t+.051,-.004),(t+.004,.001)],(115,114,98))
    core=[]
    for side in [-1,1]:
        along=[]
        for i in range(20):
            t=.045+i*(.91-clear)/19;wid=(.004+.032*t)*rng.uniform(.72,1.5)
            along.append((t,side*wid))
        core+=along if side==-1 else along[::-1]
    dab(core,dark-1)
    # Each limb grows from inside the crown, dipping near its middle and lifting
    # at the tip. Dense irregular masses interleave with elbow-shaped twig ends.
    for side in (1,-1):
        t=.025+rng.uniform(.015,.035)
        while t<.97-clear:
            step=rng.uniform(.042,.082)*(1.10 if t>.66 else .91)
            width=spread*(.016+.177*t**.86)*(1-.90*max(t-.73,0))
            width*=rng.uniform(.72,1.20)*(1+.15*math.sin(7.5*t+identity))
            if side==side_loss and abs(loss-t)<.093:width*=.52
            dep=.015+step*rng.uniform(.24,.72)
            breadth=(.024+.04*t)*rng.uniform(.64,1.27)
            lift=rng.uniform(-.016,.026)
            def at(q,v=0):
                curve=dep*(q*.56+.68*math.sin(math.pi*q)) + lift*q*q
                return t+curve+v,side*q*width
            shade=rng.uniform(-4,5)
            pigment=(dark if side>0 else middle)+shade
            # Lobe, cleft, lobe: the underside of the outer branch interrupts
            # the taper and makes some ambient sky visible between whorls.
            nodes=[at(-.06,-breadth*.52),at(.23,-breadth*.48),
                   at(.46,-breadth*.65),at(.67,-breadth*.35),
                   at(.79,-breadth*.36),at(.89,-breadth*.13),at(1, -.006),
                   at(.92,breadth*.26),at(.82,breadth*.27),
                   at(.83,breadth*.53),at(.70,breadth*.36),
                   at(.65,breadth*.73),at(.60,breadth*.44),
                   at(.48,breadth*.59),at(.41,breadth*.85),
                   at(.22,breadth*.68),at(-.04,breadth*.91)]
            dab(nodes,pigment)
            if rng.random()<.72:
                q=rng.uniform(.64,.93);hang=rng.uniform(.012,.040)
                dab([at(q-.09,.003),at(q+.04,.002),at(q+.11,hang*.46),
                     at(q+.09,hang),at(q-.01,hang*.51)],pigment-2)
            if rng.random()<(.43 if side<0 else .10):
                # Dull needles catch reflected light in irregular inner patches.
                start=rng.uniform(.07,.56);end=min(.94,start+rng.uniform(.17,.40))
                dab([at(start,-breadth*.26),at(start+.05,-breadth*.44),
                     at(end,-breadth*.34),at(end-.05,-breadth*.12),
                     at(start+.05,breadth*.05)],pigment+rng.uniform(5,12))
            # Snow sits in pockets, with no full stripe running to the axis.
            snow_patches=[(.24,.39),(.38,.45),(.42,.64),(.46,.68),(.36,.52),(.60,.78)]
            lo,hi=snow_patches[identity%6]
            if side<0 and lo<t<hi and rng.random()<.68:
                start=rng.uniform(.31,.64);end=min(.95,start+rng.uniform(.12,.31))
                snow=np.array([142,151,146])+rng.uniform(-11,13)
                dab([at(start,-breadth*.32),at(start+.025,-breadth*.52),
                     at(start+.08,-breadth*.51),at(end-.04,-breadth*.60),
                     at(end,-breadth*.45),at(end-.04,-breadth*.29),
                     at(start+.07,-breadth*.22)],snow)
            t+=step
    return marks
