"""Developed terrain, step and house projections; units for a 1000-wide picture."""
from spatial_scene import project,world,scene,smooth
import numpy as np

def projected(cam):
    return [dict(**p,poly=[project(pt,cam) for pt in p["pts"]]) for p in scene()]

def chosen():
    parts=projected('D'); hole=next(i for i,p in enumerate(parts) if p['name']=='house wall')
    f=world(0,149,47)[1]
    pts=[(241,f,4),(241,f,47),(241,f+23,47),(241,f+40,25.5),(241,f+23,4)]
    parts.insert(hole,dict(name='house near gable',poly=[project(q,'D') for q in pts],col='cream',angle=80))
    # The apron slips behind the earthen lip, which is in front of the final treads.
    fold=next(p for p in parts if p['name']=='overlapping fold')
    for p in parts:
        if p['name'].startswith(('tread ','riser ')):
            idx=int(p['name'].split()[1])
            # Dark/light shoulders along the steps widen towards the near end.
            x,y=np.mean(p['poly'],axis=0);p['poly']=[(x+(px-x)*(1+.010*idx),y+(py-y)*(1+.007*idx)) for px,py in p['poly']]
    return parts

def redesign():
    src=chosen(); out=[]
    def path(name,pts,col,a,closed=False):
        polys=smooth(pts)
        if not closed:polys += [(polys[-1][0],850),(polys[0][0],850)]
        out.append(dict(name=name,poly=polys,col=col,angle=a))
    replace=('distant foot','far escarpment','ravine right bright','right wall face','distant ravine silhouette')
    for p in src:
        nm=p['name']
        if nm=='distant foot':
            path('valley throat',[(-120,400),(225,332),(394,295),(522,270),(613,248),(672,253),(697,239),(733,235),(768,222),(842,212),(934,185),(1070,153)],'buff',-6)
            path('falcon ridge',[(-140,480),(291,385),(414,357),(535,321),(620,303),(648,285),(694,280),(726,264),(763,261),(829,227),(868,222),(905,196),(995,175),(1095,129)],'cedar',-25)
            path('opposite escarpment',[(-140,522),(302,415),(428,389),(548,348),(615,329),(656,313),(691,308),(714,291),(741,288),(774,273),(800,272),(865,242),(899,234),(934,215),(1019,190),(1080,156)],'shade',-51)
            path('quiet basin',[(-140,607),(321,495),(427,441),(504,411),(586,374),(635,366),(656,352),(713,334),(776,328),(832,307),(902,292),(962,260),(1070,234)],'violet',-18)
            path('near opposite shoulder',[(403,623),(469,563),(565,514),(600,483),(626,468),(659,432),(691,421),(718,394),(756,388),(789,375),(831,367),(869,350),(906,349),(932,336),(975,337),(1040,312)],'walnut',-26)
        if nm in replace:continue
        if nm.startswith('fir ') and int(nm[4:]) in (6,8,10):continue
        if nm in ('promontory','brow','scarp','cut face','inner rising face','folded walnut','nearest dark field','overlapping fold'):
            # Reorganise the whole supporting landform: foreshorten its upper rim past the stair,
            # steepen the drop below it, preserve house contacts and near folds.
            pts=[]
            for x,y in p['poly']:
                dist=max(0,x-460);shift=min(1,dist/125.)
                xx=x-.54*dist
                yy=y+dist*.94*(.46+.54*shift)
                pts.append((xx,yy))
            p=dict(p,poly=pts)
            if nm=='overlapping fold':
                # One locatable cheek with a diagonal blocking edge cuts through the final few treads.
                pp=[(-350,420),(-55,310),(12,291),(96,275),(160,268),(214,269),(244,262),(284,270),(317,278),(359,271),(391,257),(416,250),(432,246),(446,240),(454,231),(466,222),(474,222),(484,229),(491,233),(496,241),(501,250),(508,252),(509,281),(517,297),(516,314),(530,347),(544,359),(554,391),(574,428),(578,447),(602,499),(613,542),(659,629),(679,718)]
                p=dict(p,poly=smooth(pp)+[(723,850),(-350,850)],col='earth',angle=65)
            if nm=='folded walnut':
                pp=[(-340,457),(-50,351),(57,324),(114,309),(172,287),(212,287),(252,275),(286,284),(318,290),(350,281),(397,260),(431,251),(449,243),(459,231),(469,224),(478,228),(486,238),(493,263),(500,278),(499,291),(508,313),(510,337),(523,352),(538,397),(556,426),(578,491),(594,518),(606,574),(667,705)]
                p=dict(p,poly=smooth(pp)+[(690,850),(-340,850)],col='heart',angle=71)
        out.append(p)
    return out
