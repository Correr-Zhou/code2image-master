import numpy as np

def broken_end(scene,points):
    """Three prismatic wood splinters and an inclined fracture at the dead end."""
    x,y,r=points[-1];x0,y0,_=points[-2]
    dx=x-x0;dy=y-y0;length=np.hypot(dx,dy);dx/=length;dy/=length
    sl,X,Y=scene.patch(x,y,r*4.8,r*4.8)
    u=(X*dx+Y*dy)/r;v=(X*(-dy)+Y*dx)/r
    edge=.65+.57*v+.44*np.sin(5.3*v+.7)+.16*np.sin(12*v-1)
    h=(.66+.22*v-.12*u)*r
    foot=np.clip((edge-u)*7,0,1)*np.clip((1-np.abs(v))*7,0,1)*np.clip((u+2)*3,0,1)
    # Recessed surface behind the high snapped rim, with two angular wood fibres.
    local=scene.h[sl]; wound=(u>-.72)&(np.abs(v)<1.1)
    local[wound]=np.minimum(local[wound],((np.maximum(0,-.55-u)*r*4)+h*.64*foot)[wound])
    facet=h*foot*(1-.23*np.clip((u+.6)*2,0,1))
    facet+=r*.35*np.exp(-((v+.42)/.12)**2)*np.clip((1.5-u)*2,0,1)*foot
    scene.add(sl,facet,scene.wood)
