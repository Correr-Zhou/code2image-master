"""Cable transfer assemblies. y=0 is the top of the exposed arrival deck."""
import numpy as np

def carriage(m,cx=-10.65,cz=-3.70,detail=False):
    # The car's level boarding sill faces the recessed edge of the arrival platform.
    def ring(w,d,y,cut=.28):
        p=[(-w/2+cut,-d/2),(w/2-cut,-d/2),(w/2,-d/2+cut),(w/2,d/2-cut),
           (w/2-cut,d/2),(-w/2+cut,d/2),(-w/2,d/2-cut),(-w/2,-d/2+cut)]
        return [(cx+x,y,cz+z) for x,z in p]
    for a,b,mat in [
        ((3.25,1.52,-.37),(3.90,2.05,-.09),'iron'),
        ((3.90,2.05,-.09),(4.10,2.10,.55),'skin'),
        ((4.10,2.10,.55),(4.10,2.10,.70),'cream'),
        ((4.10,2.10,.70),(3.83,1.97,2.17),'glass'),
        ((3.83,1.97,2.17),(4.12,2.15,2.23),'deep'),
        ((4.12,2.15,2.23),(3.72,1.93,2.48),'cream')]:
        m.prism(ring(*a),ring(*b),mat)
    # A cable bogie pivots above the vehicle's centre of gravity.
    mast=9.84; t=(cx+93)/(mast+93);yc=10.3+(8.45-10.3)*t-5.4*4*t*(1-t)
    m.box(cx,yc+.055,cz,1.40,.16,.20,'steel')
    for x in [cx-.48,cx+.48]:
        m.rod((x,yc+.13,cz-.12),(x,yc+.13,cz+.12),.19,'rubber',12)
    m.beam((cx-.52,yc-.05,cz),(cx-.65,2.86,cz+.23),.13,.17,'steel')
    m.beam((cx+.48,yc-.05,cz),(cx-.65,2.86,cz+.23),.105,.13,'brace')
    for dz in [-.45,.45]:
        m.beam((cx-.65,2.86,cz+.23),(cx+.35,2.46,cz+dz),.14,.15,'steel')
    if detail:
        for side in [-1,1]:
            for x in [-1.76,-.70,.23,.86,1.76]:
                m.beam((cx+x,.66,cz+side*1.058),(cx+x*.94,2.18,cz+side*.99),.05,.06,'skin')
            m.box(cx,.71,cz+side*1.057,3.52,.07,.045,'cream')
        for z in [-.66,0,.66]:
            m.beam((cx-2.06,.68,cz+z),(cx-1.92,2.17,cz+z*.93),.055,.07,'cream')
        m.box(cx,.32,cz+1.058,3.50,.105,.03,'rust')
        for x in [-.68,.23]:
            m.beam((cx+x,.03,cz+1.034),(cx+x,.62,cz+1.055),.026,.028,'iron')
        m.box(cx-.08,1.01,cz+1.055,.22,.044,.060,'cream')
        for x in [cx-1.23,cx+1.23]:
            m.box(x,-.16,cz,.24,.24,2.19,'rubber')
        m.box(cx-.55,2.52,cz,1.07,.12,.63,'slate')

