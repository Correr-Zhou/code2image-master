"""Mineral deposition and salt crust at publication scale, in the shared map coordinates."""
import numpy as np
from scipy.spatial import cKDTree

def fracture_distance(size, rng, resize):
    """Edges of a warped cell mosaic. Return geological seams, in output-pixel units."""
    w,h=size
    gx,gy=w//2,h//2
    mx,my=np.meshgrid(np.arange(gx,dtype=np.float32)*w/gx,np.arange(gy,dtype=np.float32)*h/gy)
    sites=rng.uniform((-90,-90),(w+90,h+90),size=(int(w*h/2900),2))
    def wavy(n,m):
        return resize(rng.normal(size=(m,n)).astype('float32'),(gx,gy))
    sample=np.stack((mx+wavy(47,25)*5+wavy(135,77)*1.6,my+wavy(41,22)*6+wavy(104,67)*2),axis=-1)
    dist,_=cKDTree(sites).query(sample,k=2)
    return np.maximum(0,resize(dist[...,1]-dist[...,0],size))

def deposit(rgb,d,low,v,apron,wet,bed,broad,size,rng,noise,resize,smooth,blend):
    w,h=size
    grain=rng.normal(0,1,(h,w)).astype('float32')
    grit=noise(size,(w//3,h//3),rng)
    breakup=noise(size,(w//13,h//13),rng)
    rock=noise(size,(w//38,h//38),rng)
    clouds=noise(size,(13,8),rng)
    seam=fracture_distance(size,rng,resize)
    dry=smooth(-.10,.30,d)
    # Old evaporation rafts form broad quiet families separated by discontinuous capillary cracks.
    salt=smooth(-.82,.92,clouds+.60*bed+.25*rock)*dry
    crust=smooth(-.36,1.1,breakup*.39+rock*.4+bed*.30)
    fault=np.exp(-(seam/(1.0+.34*crust))**2)
    rim=np.exp(-((seam-3.0)/1.65)**2)
    rgb=blend(rgb,[167,145,112],fault*salt*(.16+.18*crust))
    rgb=blend(rgb,[255,246,219],rim*salt*(.14+.19*crust))
    # Lower carbonate terraces weather along one shore. Measured concentration defines the
    # island apron; see the unmodified raw terminal arrays saved by the --field option.
    body=apron+.022*rock+.008*breakup
    grouping=smooth(.063,.17,body)*smooth(.26,.11,body)*dry
    rgb=blend(rgb,[197,171,128],grouping*(.23+.12*crust))
    for level,weight in [(.058,.15),(.105,.21),(.166,.20)]:
        lamina=np.exp(-((body-level)/.011)**2)*smooth(.008,.055,apron)
        rgb=blend(rgb,[252,240,211],lamina*weight*dry)
    # A ragged high-water line and discontinuous pale gypsum rims interrupt the wet/dry step.
    zd=d+.015*rock+.004*breakup+.0018*grit
    bank=np.exp(-((zd-.173)/.20)**2)
    banding=(.50+.50*np.cos(zd*86+rock*.8))**2
    rgb=blend(rgb,[244,218,170],bank*banding*(.21+.17*crust))
    for level,width,weight in [(-.26,.009,.32),(-.174,.012,.32),(-.09,.014,.42),
                               (.027,.014,.47),(.083,.010,.35),(.156,.018,.47),
                               (.231,.016,.43),(.35,.013,.36),(.47,.011,.30),(.60,.014,.21)]:
        stria=np.exp(-((zd-level)/width)**2)*(.28+.72*crust)
        rgb=blend(rgb,[250,239,199],stria*weight)
    brine=smooth(-.04,-.34,d)
    # Diffuse plumes in the lowest brine. Channels are more legible where a thick pan changes color.
    current=noise(size,(16,47),rng)
    rgb=blend(rgb,[77,154,140],brine*(.17+.22*smooth(-.82,.94,current+.65*clouds)))
    rgb=blend(rgb,[37,104,105],brine*smooth(-.62,1.02,bed+.44*current)*.20)
    # Interface faults, copper deposits and chalk ribs are contours of the computed concentrations.
    cv=v+smooth(.01,.18,v)*(.022*breakup+.013*rock+.006*grit)
    cap=smooth(.18,.34,cv)*(.32+.68*crust)
    rgb=blend(rgb,[80,77,58],cap*dry*.40)
    rgb=blend(rgb,[34,79,75],cap*(1-dry)*.43)
    edge=np.exp(-((cv-.105)/.033)**2)*smooth(.027,.17,low)
    rgb=blend(rgb,[248,231,183],edge*(.48+.25*crust))
    amber=np.exp(-((cv-.218)/.050)**2)*(.28+.72*smooth(-.36,.95,rock+grit*.22))
    rgb=blend(rgb,[190,136,84],amber*(.25+.37*dry))
    split=np.exp(-((cv-.31)/.027)**2)*smooth(-.20,.70,breakup+rock*.57)
    rgb=blend(rgb,[228,207,144],split*.50)
    # Dry microcrystalline salt is particulate, with sparse flecks in the thickest material.
    scale=1.6+2.2*salt+2.1*bank+1.1*smooth(.045,.24,v)
    rgb+=((grain*.75+grit*.85+breakup*.65)*scale)[...,None]
    speck=smooth(1.28,2.08,grit*.9+grain*.3)*(.4+.6*crust)
    rgb=blend(rgb,[253,244,217],speck*(.16+.26*bank+.19*salt))
    return rgb
