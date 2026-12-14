"""Section through the broken bay: sky, exposed rebate, fracture, cornice."""
import numpy as np
import math
from scene import BAYS,OPEN_BAY,roof
from wax import mix
def reveal(s,cam,formal,polish=False):
    pr=cam.project; yy0,yy1=BAYS[OPEN_BAY:OPEN_BAY+2]
    def xyz(u,v,h=0):
        x=-2.5+1.85*u;return (x,yy0+(yy1-yy0)*v,roof(x)+h)
    def poly(q,c,pal,a,u=18,d=.5):s.patch(pr([xyz(*r) for r in q]),c,pal,a,u,d)
    def line(q,c,w):s.line(pr([xyz(*r) for r in q]),c,w)
    # Reveal a narrow sky gradient with horizontal wax strokes through missing glass.
    for j in range(36):
        u0=j/36; u1=(j+1.03)/36;c=mix('#f3dfac','#aac8ce',u0*.94)
        s.fill(pr([xyz(u0,0),xyz(u1,0),xyz(u1,1),xyz(u0,1)]),c,.41)
    # Depth of metal and putty around the opening. Side and sill turn visible planes.
    for q,c in [([(0,0,0),(1,0,0),(1,0,-.095),(0,0,-.095)],'#405364'),
                ([(0,0,-.095),(0,1,-.095),(0,1,0),(0,0,0)],'#455767'),
                ([(0,1,-.075),(1,1,-.075),(1,1,0),(0,1,0)],'#746c5d'),
                ([(1,0,0),(1,1,0),(1,1,-.075),(1,0,-.075)],'#766e58')]:
        poly(q,c,[mix(c,'#afa088',.6),mix(c,'#324555',.54)],-18,10,.75)
    for q in [[(0,0,-.09),(0,1,-.09),(1,1,-.09)],[(0,0,-.09),(1,0,-.09),(1,1,-.09)]]:
        line(q,'#394957',2.5)
    line([(0,1,-.047),(1,1,-.047)],'#d1b182',1.5)
    line([(0,0,-.048),(0,1,-.048)],'#d0b489',1.0)
    # Distinct jagged shards remain in two corners; their rim has a separate edge.
    for edge in [[(0,.78),(.075,.84),(.115,.77),(.124,.90),(.22,.83),(.17,.95),(.29,1),(0,1)],
                 [(.81,0),(.835,.065),(.88,.042),(.915,.13),(.945,.26),(.96,.16),(1,.25),(1,0)]]:
        if polish and edge[0][0]>.5:continue
        q=[(u,v,.005) for u,v in edge];poly(q,'#839faa',['#adc2c3','#c9d6ce'], -22,10,.52)
        line(q[:-1],'#e2e8d7',1.35)
    # Recurring drifts end at the opening; build a white cap and its cold broken edge.
    for side in [0,1]:
        if polish and side==1:continue
        p=[]
        for j in range(44):
            t=j/43
            h=.023+.020*(1+math.sin(t*19+side))+.032*max(0,math.sin(t*42))**3
            v=h if side==0 else 1-h
            p.append((t,v,.023))
        edge=p+[(q[0],q[1],q[2]-.052) for q in p[::-1]]
        poly(edge,'#849cb1',['#708699','#a4b3bc'],-18,10,.67)
        poly(p+[(1,side,.037),(0,side,.037)],'#e4e2ce',['#c6d0d0','#efe6d3'],-16,13,.58)
    if polish:
        # A broad, vacant, two-step ledge. The exposed timber turns up the jamb.
        # The cold inner cut and the honeyed bearing surface have separate contours.
        poly([(0,.86,.004),(.94,.86,.004),(1,1,.004),(0,1,.004)],
             '#ae875b',['#c8a16d','#8e755c','#d3ad77'],-17,13,.84)
        poly([(.94,0,.004),(1,0,.004),(1,1,.004),(.94,.86,.004)],
             '#938062',['#ad9470','#c4a378','#796b59'],-50,12,.72)
        poly([(0,.86,.005),(.94,.86,.005),(.94,.86,-.038),(0,.86,-.038)],
             '#4d5452',['#756f60','#353e43'],-16,10,.63)
        poly([(.94,0,.005),(.94,.86,.005),(.94,.86,-.038),(.94,0,-.038)],
             '#515c5c',['#73796c','#474c4c'],-50,9,.7)
        line([(0,.895,.007),(.944,.895,.007),(.954,0,.007)],'#d2b284',1.0)
        line([(.004,.99,.011),(.997,.99,.011),(.998,.02,.011)],'#595648',1.4)
        # Putty and snow survive in separated deposits against a long length of bare sill.
        for u0,u1 in [(.009,.133),(.222,.267),(.792,.82)]:
            q=[(u0,.98,.018),(u0+.010,.948,.028),(u0+(u1-u0)*.5,.936,.037),(u1-.012,.954,.03),(u1,.963,.011)]
            poly(q+[(u1,.988,.016),(u0,.986,.016)],'#d0d3c4',['#f0e6ce','#9fafb2'],-15,4,.8)
        for u in [.32,.55,.73]:
            line([(u,.939,.012),(u+.010,.939,.012)],'#5e574b',1.65)
    if formal:
        for t in [.13,.34,.67,.88]:
            line([(t,.998,-.032),(t+.009,.998,-.034)],'#4c4645',1.9)
