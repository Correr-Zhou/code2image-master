"""Last Stop, in Miniature. The set is drawn in prototype metres at 1:76."""
import json, math, random
from pathlib import Path
import numpy as np
from geometry import *

P=json.loads(Path(__file__).with_name('parameters.json').read_text())
X=P['tram_centre_x_m']; HUT=P['shelter_centre_x_m'];Y=-.82;GAUGE=P['rail_gauge_m'];TOP=.35
M=material
iron=M('#323d3e',.065,64,0,5);black=M('#262f32',.04,45,0,5)
steel=M('#929b99',.24,110,0,5);bright=M('#b9bcb2',.32,84)
teal=M(P['enamel'],.095,66,0,3);deep=M('#164d4d',.055,62,0,3)
cream=M(P['upper_sash'],.055,46,0,3);brass=M('#cba46b',.18,68,0,5)
wood=M('#8c5d3c',.036,55,0,1);oak=M('#ab7a4e',.05,50,0,1)
roof=M(P['roof'],.035,41,0,6);rust=M('#805644',.045,45,0,5)
glass=M('#accbd0',.1,98,0,7);bulb=M('#ffcd87',.07,65,5.3)
creamlight=M('#ffe2aa',.04,45,4.5)
sheltergreen=M('#45605c',.06,54,0,3);seat=M('#a07650',.06,60,0,1)
concrete=M('#99968b',.019,20,0,2)
def carriage():
    # Wheel axes share the rail centres. The wheel tread is tangent to TOP.
    rad=.335;cz=TOP+rad
    for dx in [-1.97,1.97]:
        ax=X+dx
        rod((ax,Y-.85,cz),(ax,Y+.85,cz),.115,iron)
        for side in [-1,1]:
            yy=Y+side*GAUGE/2
            rod((ax,yy-.078,cz),(ax,yy+.078,cz),rad,steel,n=32)
            rod((ax,yy+side*.080,cz),(ax,yy+side*.094,cz),rad*.92,black,n=32)
            rod((ax,yy-side*.077,cz),(ax,yy-side*.111,cz),rad+.031,iron,n=32)
    box(X,Y,.765,6.52,1.87,.22,black)
    shell(X,Y,[(.947,7.04,1.90,.46),(1.04,7.31,2.09,.48),(1.20,7.47,2.16,.50),(1.92,7.47,2.16,.50)],teal,caps=False)
    shell(X,Y,[(1.92,7.49,2.18,.50),(1.968,7.49,2.18,.50),(1.991,7.45,2.14,.49)],brass,caps=False)
    # Upper sash is an actual open shell, with transmitted rooms between posts.
    a=rounded_ring(X,Y,1.986,7.43,2.13,.48)
    b=rounded_ring(X,Y,2.96,7.35,2.054,.46)
    bridge(a,b,glass)
    for s in [-1,1]:
        yy=Y+s*1.065
        for dx in [-3.23,-2.43,-1.445,-.481,.481,1.445,2.43,3.23]:
            zz=1.97
            beam((X+dx,yy,zz),(X+dx,Y+s*1.03,2.99),.085,.104,cream)
        for dx in [-2.82,2.82]:
            box(X+dx,yy+s*.025,1.033,.785,.058,1.036,wood)
            box(X+dx,yy+s*.025,2.82,.785,.058,.117,wood)
            for offset in [-.37,0,.37]:
                box(X+dx+offset,yy+s*.025,2.066,.045,.058,.763,wood)
            for k in [-1,1]:
                box(X+dx+k*.184,yy+s*.05,2.412,.306,.016,.023,brass)
            box(X+dx,yy+s*.037,.88,.83,.25,.095,iron)
        box(X,yy,2.86,4.79,.065,.13,cream)
    for s in [-1,1]:
        end=X+s*3.715
        for dy in [-.58,0,.58]:beam((end,Y+dy,1.976),(end-s*.04,Y+dy,2.98),.058,.06,cream)
        rod((end,Y,1.547),(end+s*.104,Y,1.547),.176,brass,n=32)
        rod((end+s*.105,Y,1.547),(end+s*.12,Y,1.547),.131,bulb,n=32)
    shell(X,Y,[(2.929,7.40,2.10,.46),(3.079,7.49,2.15,.48)],cream)
    shell(X,Y,[(3.06,7.64,2.29,.53),(3.13,7.71,2.34,.55),(3.205,7.66,2.29,.54),(3.28,7.39,2.04,.48),(3.333,6.99,1.68,.37)],roof)
    shell(X,Y,[(3.312,6.18,1.27,.26),(3.49,6.08,1.23,.24)],wood)
    shell(X,Y,[(3.47,6.26,1.36,.27),(3.54,6.28,1.35,.28),(3.589,6.03,1.10,.23)],roof)

def waiting_room():
    cx=HUT;cy=2.10
    for xx in [cx-2.26,cx+2.26]:
        for yy in [cy-.75,cy+.75]:
            box(xx,yy,.55,.115,.115,2.38,sheltergreen)
            box(xx,yy,.55,.20,.20,.14,iron)
    for i in range(8):
        box(cx,cy+.76,.94+i*.133,4.55,.085,.122,wood)
    for xx in [cx-1.45,cx+1.45]:
        for yy in [cy-.04,cy+.37]:box(xx,yy,.55,.082,.082,.45,iron)
    for i in range(4):box(cx,cy-.04+i*.123,.978,3.74,.110,.070,seat)
    for i in range(3):box(cx,cy+.42,1.18+i*.13,3.74,.073,.105,seat)
    for sign in [-1,1]:
        y=cy+sign*1.06
        q=[(cx-2.615,y,2.92),(cx+2.615,y,2.92),(cx+2.615,cy,3.37),(cx-2.615,cy,3.37)]
        face(q,M(P['shelter_roof'],.039,48,0,5))
        face([(a,b,c-.049) for a,b,c in q],wood)
        box(cx,y,2.85,5.25,.075,.105,wood)
    box(cx,cy-.75,2.77,4.87,.137,.16,sheltergreen)
    box(cx,cy+.75,2.77,4.87,.137,.16,sheltergreen)
    bx=cx-.47;by=cy-.5
    rod((bx,by,2.72),(bx,by,3.08),.025,iron)
    rod((bx,by,2.66),(bx,by,2.80),.193,deep,.064)
    ball(bx,by,2.65,.126,.126,.095,creamlight)
    lights.append(((bx,by,2.53),(8.17,4.16,1.28),.055))
def platform_base():
    # A chamfered walnut fillet, a pale laminated deck and turf above the cut.
    shell(0,0,[(-.85,19.79,7.52,.15),(-.78,20.02,7.72,.13),(-.68,20.06,7.76,.125),(-.65,19.97,7.67,.10),(-.21,19.97,7.67,.10),(-.16,20.0,7.70,.10)],M('#775038',.054,56,0,1))
    shell(0,0,[(-.16,20.0,7.70,.10),(-.075,20.0,7.70,.10)],M('#b7996e',.027,28,0,1))
    box(0,0,-.076,19.96,7.66,.202,M('#625e40',.008,16,0,4))
    for i in range(20):
        x=-9.05+i*.95
        box(x,1.837,.126,.942,2.886,.415,concrete)
        box(x,.489,.34,.937,.28,.211,M('#b8b3a1',.015,22,0,2))
    # The floor extends through the whole background at this camera angle.
    face([(-500,-500,-.852),(500,-500,-.852),(500,500,-.852),(-500,500,-.852)],M('#444e60',0,1,0,8))
def track():
    for i in range(35):
        x=-9.74+i*.55
        box(x,Y,.132,.232,2.08,.118,M('#625a50',.019,24,0,1))
    for sign in [-1,1]:
        y=Y+sign*GAUGE/2
        for z,w,h,mat in [(.25,.14,.025,rust),(.273,.041,.052,rust),(.325,.077,.022,steel),(.347,.073,.003,bright)]:
            box(-.38,y,z,19.17,w,h,mat)
    # Two triangulated fixed legs catch the buffer beam from behind.
    for sign in [-1,1]:
        yy=Y+sign*GAUGE/2
        beam((8.49,yy,TOP),(9.00,yy,1.04),.115,.14,iron)
        beam((9.25,yy,TOP),(9.0,yy,1.04),.12,.115,iron)
    box(8.968,Y,.973,.232,2.08,.29,M('#ab6147',.035,38,0,1))
def lamp():
    x,y=-7.06,1.54
    rod((x,y,.547),(x,y,.65),.164,iron)
    rod((x,y,.65),(x,y,1.24),.096,sheltergreen,.077)
    rod((x,y,1.24),(x,y,4.50),.071,sheltergreen,.046)
    tube([(x,y,4.47),(x+.07,y,4.64),(x+.18,y,4.70),(x+.41,y,4.69),(x+.50,y,4.57)],.042,sheltergreen)
    rod((x+.50,y,4.38),(x+.50,y,4.56),.214,deep,.065,n=18)
    ball(x+.50,y,4.38,.143,.143,.115,bulb)
    lights.append(((x+.50,y,4.23),(4.6,2.45,1.0),.09))
def draw(detail=True):
    platform_base();track();carriage();waiting_room();lamp()
    if detail:
        from fittings import develop
        develop()
