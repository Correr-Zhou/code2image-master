"""Scene assembly and the common floor, placement, two-link poses and contact guides."""
from geometry import V,ik,limb,Camera
import numpy as np
FLOOR=661
childlegs=[ik((355,542),(292,640),68,66,(400,630)),ik((389,542),(411,640),65,64,(465,608))]
adultlegs=[ik((841,434),(807,645),118,113,(750,548)),ik((898,437),(942,645),116,110,(995,565))]
adultarm=ik((834,265),(642,322),115,112,(780,440))
def reach(p):return ik((386,427),(537-p['reach_withdrawal'],383),88,80,(460,520))
def slab(g,pts,y,c,**kw):
    g.world([(x,y,z) for x,z in pts],c,**kw)
def projected_shadow(g,pts,z,c):
    h=FLOOR-pts[:,1]
    g.world(np.c_[pts[:,0]+h*.34,np.full(len(h),FLOOR),z-h*.67],c,edge='worn')
def floor(g):
    slab(g,[(-1700,550),(2200,550),(2200,-1200),(-1700,-1200)],FLOOR,'a0b2af',stock=2)
    for j,x in enumerate(range(-1500,2300,215)):
        slab(g,[(x,550),(x+2,550),(x+2,-600),(x,-600)],FLOOR,'839c9d')
    for z in [420,227,31,-165,-380]:
        slab(g,[(-1500,z),(2400,z),(2400,z-2),(-1500,z-2)],FLOOR,'859b9b')
    # Reflected window jambs and highlights are mirror projections through y = floor.
    # Break horizontal sections of the reflection into shallow puddle strips.
    rng=np.random.default_rng(188)
    bands=[(436,464),(462,527),(623,726),(883,916),(934,990),(1150,1231)]
    def mirror_piece(coords,color):
        g.world([(x,2*FLOOR-y,470) for x,y in coords],color,edge='tear',stock=2,grain=.8)
    # Interrupted reflections come from the bright glass and dark mullions. Each
    # little horizontal change in the wet surface breaks a different portion of a pane.
    for j,(x1,x2) in enumerate(bands):
        y=609
        while y>191:
            h=int(rng.choice([3,5,8,14,22,34,48]))
            a,b=rng.integers(-13,12,2)
            l=x1+a;r=x2+b
            mirror_piece([(l-4,y),(l+(r-l)*.46,y+2),(r-5,y-1),(r+3,y-2),
                          (r,y-h*.42),(r+5,y-h*.46),(r-6,y-h),
                          (l+11,y-h+2),(l-6,y-h-1),(l-2,y-h*.58),
                          (l-12,y-h*.55),(l+2,y-h*.5)],
                         ['c3cbbc','b4c4ba','cbd0bb'][int(rng.integers(3))])
            if h>15:
                k=rng.uniform(.23,.79)
                mirror_piece([(l-7,y-h*k),(l+8,y-h*k+.6),(r+12,y-h*k-1),
                              (r-5,y-h*k-2),(l+3,y-h*k-1)],'9fafaa')
            y-=h+int(rng.choice([3,4,6,9,21]))
    for x in [428,922,1370]:
        for y,h,dx in [(535,21,2),(500,4,-1),(462,32,6),(403,10,3),(367,26,9),(320,5,-3),(277,33,5)]:
            mirror_piece([(x+dx,y),(x+dx+7,y-1),(x+dx+10,y-h),(x+dx+4,y-h-1)],'899f9f')
    # Glancing shallow pools around the wet boots and along the near machine base.
    for cx,cz,rx,rz in [(312,-47,58,9),(410,-45,40,8),(95,186,83,13),(1040,32,93,14)]:
        left=cx-rx;right=cx+rx
        slab(g,[(left,cz),(cx-rx*.74,cz+rz*.54),(cx-rx*.15,cz+rz*.39),
                (cx,cz+rz),(cx+rx*.72,cz+rz*.60),(right,cz+.8),
                (cx+rx*.41,cz-rz*.26),(cx+rx*.20,cz-rz),(cx-rx*.16,cz-rz*.65),
                (cx-rx*.7,cz-rz*.76)],FLOOR,'91a9a9',edge='tear',stock=3)
        slab(g,[(left,cz-1),(cx,cz-2.7),(cx+rx*.30,cz-1.6),(cx-rx*.35,cz)],
             FLOOR,'c3cbbd',edge='tear')
    for j in childlegs+adultlegs:projected_shadow(g,limb(j,[21,17,12]),-21,'8b9e9e')
    for x,z in [(540,-67),(819,-62),(582,18),(802,28)]:
        projected_shadow(g,V([(x,513),(x+15,513),(x+15,661),(x,661)]),z,'889a98')
def bench(g):
    g.reset()
    for x,z in [(579,17),(806,19),(537,-73),(820,-73)]:
        g.rect(x,511,13,148,'54646a',z,edge='worn',stock=2)
        g.rect(x,526,4,134,'85928b',z-1)
    slab(g,[(553,31),(840,31),(857,-92),(514,-92)],510,'b5a283',edge='worn',stock=4,lift=.8)
    for z in [9,-24,-63]:slab(g,[(548+(z-9)*.31,z),(846-(z-9)*.12,z),(846-(z-9)*.12,z-1.7),(548+(z-9)*.31,z-1.7)],510,'897d6c')
    g.poly('M 514 510 L 857 510 856 526 515 528 Z','817b70',-92,edge='tear')
    g.poly('M 516 510 L 855 510 852 514 665 514 588 516 520 515 Z','d2b895',-93,edge='worn')
