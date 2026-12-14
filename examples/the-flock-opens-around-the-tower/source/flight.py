"""Seeded, locally interacting birds navigating a masonry tower. Lengths in metres."""
import numpy as np
from scipy.spatial import cKDTree

def simulate(c, direct=False):
    rng=np.random.default_rng(c["seed"] + 7967*direct)
    n=c["particles"]
    obstacle=c["obstacle"]
    dt=c["step_seconds"]
    # Flocks approach in loose family-sized packets of varying span and elevation.
    count=74
    hubs=np.linspace(-80,75,count)+rng.uniform(-1.6,1.6,count)
    group=rng.choice(count,n,p=(p:=rng.uniform(.5,2.8,count))/p.sum())
    travel=rng.normal(hubs[group],rng.uniform(1.5,5,count)[group],n)
    s=rng.choice([-1,1],n,p=[.44,.56])
    bias=rng.normal(0,1.9,count)[group]+rng.normal(0,.91,n)
    zi=rng.uniform(-8,7,count)[group]+rng.normal(0,1.1,n)
    rate=rng.uniform(3.6,4.25,n)
    x=travel-34
    phase=rng.uniform(-.6,.6,count)[group]
    altered=c.get("structure")=="reunion"
    def guide(x):
        u=x-obstacle["cx"]
        awareness=obstacle["awareness"]
        wave=1.8*np.sin(x/9.1+.5)+1.35*np.sin(x/18-1.1)
        if direct:
            wave=.115*x+3.1*np.sin((x+10)/12.)+2.7
        if altered:
            # Compress the downstream wake and bank its unified outlet sharply upward.
            wave+= .052*x+3.8*np.tanh((x-18)/8.5)+1.45*np.sin((x+9)/13.)
        length=np.where(u<0,awareness*1.13,awareness*(.76 if altered else 1.27))
        fork=np.exp(-.5*(u/length)**2)
        if altered: fork*=1+.05*np.tanh(-u/12.)
        amp=np.where(s>0,13.6,-9.8) if not altered else np.where(s>0,15.7,-8.0)
        y=obstacle["clock_y"]+2.0+wave+amp*fork
        y+=bias*(.46+.59*(1-fork))*(1-.60*np.exp(-((u-24)/12)**2)*altered)+.68*np.sin(x/4+phase+bias)*np.cos(x/12+zi*.22)
        z=obstacle["cz"]+zi*(1-.57*fork)*(1-.55*np.exp(-((u-24)/15)**2)*altered)+np.where(s>0,-4.7,8.5)*fork+1.6*np.sin((x+zi)/10)
        return np.c_[x,y,z]
    pos=guide(x)
    pos[:,1:]+=rng.normal(0,.9,(n,2))
    vel=guide(x+.01)-guide(x)
    vel*=rate[:,None]/.01
    history=[]
    clearance=1e9
    for step in range(round(c["time_seconds"]/dt)+1):
        if step>=round(c["time_seconds"]/dt)-10:
            history.append(pos.copy())
        if step==round(c["time_seconds"]/dt): break
        delta,ids=cKDTree(pos).query(pos,k=11,distance_upper_bound=c["interaction_radius"])
        delta,ids=delta[:,1:],ids[:,1:]
        hit=np.isfinite(delta)
        ids=np.minimum(ids,n-1)
        weight=hit*np.exp(-np.minimum(delta,30)**2/4.2)
        count_w=weight.sum(1)[:,None]+1e-7
        offset=pos[ids]-pos[:,None,:]
        alignment=((vel[ids]-vel[:,None,:])*weight[:,:,None]).sum(1)/count_w
        cohesion=(offset*weight[:,:,None]).sum(1)/count_w
        sep=np.maximum(0,c["separation_radius"]-np.minimum(delta,30))/np.maximum(.06,np.minimum(delta,30))
        separation=-(offset*sep[:,:,None]).sum(1)
        look=guide(pos[:,0]+1.4)
        target=look-pos
        target[:,0]=1.4
        speed=rate*(1-.48*np.exp(-((pos[:,0]-21)/9)**2)*altered)
        target*=speed[:,None]/1.4
        acceleration=(target-vel)*.95+.42*alignment+.36*cohesion+3.6*separation
        # Avoid the expanded vertical tower envelope independently of flock guidance.
        radial=pos[:,[0,2]]-np.array([obstacle["cx"],obstacle["cz"]])
        d=np.linalg.norm(radial,axis=1)
        below=pos[:,1] < obstacle["tip"]+1.0
        force=np.maximum(0,obstacle["half_width"]*1.415+2.0-d)*below
        acceleration[:,0]+=8*force*radial[:,0]/np.maximum(.1,d)
        acceleration[:,2]+=8*force*radial[:,1]/np.maximum(.1,d)
        vel+=dt*acceleration
        pos+=dt*vel
        if below.any(): clearance=min(clearance,float(d[below].min()))
    return pos,vel,np.array(history),group,float(clearance)
