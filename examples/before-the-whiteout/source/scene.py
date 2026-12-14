"""World geometry in metres. Water is the y=0 plane; z increases away from shore."""
import math
import numpy as np

VIEWS = [
    (-9, 3.5, -37, 8, 4, 44, 55),
    (1, 6, -33, 14, 5, 48, 57),
    (9, 2.9, -32, 14, 5.8, 45, 53),
    (-21, 7.8, -41, 10, 6.2, 45, 56),
    (8, 9, -53, 11, 6.2, 42, 56),
    (-5, 4.0, -25, 14, 5.8, 50, 62)
]
TREES = [(15.2, 42, 3.7), (17.5, 43, 5.3), (19.7, 43, 7.4),
         (20.65, 41.6, 4.1), (22.4, 41.5, 9.7), (24.1, 42.7, 6.7),
         (26.8, 41.2, 11.0), (28.5, 42.6, 6.2), (30.8, 44.0, 5.5),
         (32.8, 44.5, 3.0), (34.6, 45.4, 2.5), (13.0, 42.1, 2.4)]
BANK = [(6,0,40),(8.5,.5,40.5),(11.3,.6,40),(13,.9,41),(17,1,40.5),
        (20,1.4,42),(22,1.1,39.8),(25,1.3,40),(28,1.0,40),(31,1.25,41.5),
        (36,.65,42.2),(43,.2,47),(46,0,49)]
RIDGE = [(-220,17),(-110,28),(-95,27),(-82,37),(-76,35),(-64,44),(-60,43),
         (-53,53),(-48,55),(-43,53),(-37,47),(-33,49),(-25,40),(-20,39),
         (-16,34),(-9,32),(-3,27),(2,27),(9,20),(16,21),(26,16),(36,13),
         (57,17),(69,15),(80,24),(94,22),(108,32),(120,35),(175,42)]
def projector(camera):
    x,y,z,tx,ty,tz,angle=camera
    origin=np.array([x,y,z],float); f=np.array([tx,ty,tz])-origin; f/=np.linalg.norm(f)
    r=np.cross([0,1,0],f); r/=np.linalg.norm(r); up=np.cross(f,r)
    focal=500/math.tan(math.radians(angle/2))
    def project(point):
        v=np.asarray(point)-origin
        depth=v@f
        return (500+focal*(v@r)/depth,281.25-focal*(v@up)/depth)
    return project

def world_layout(camera, revision=0):
    p=projector(camera)
    # The wider pass changes the geography of the inlet as one unit.
    offset=0 if revision==0 else 2.4
    trees=[]
    for i,(x,z,h) in enumerate(TREES):
        x+=offset
        y=0.6+0.25*math.sin(i)
        root=p([x,y,z]);tip=p([x,y+h,z]); reflected=p([x,-(y+h),z])
        trees.append((root,tip,reflected,p([x,0,z]),i))
    shore=[p([x+offset,h,z]) for x,h,z in BANK]
    toe=[p([x+offset,-.05,z-.5]) for x,h,z in BANK]
    ridgeline=[p([x,y,143+10*math.cos(x*.035)]) for x,y in RIDGE]
    return trees,shore,toe,ridgeline,p([5,0,350])[1]

def drawn_layout(revision=0):
    # A directly composed entrance from the left, with the distant barrier on the right.
    base=349 if not revision else 320
    trees=[]
    for i,(x,h) in enumerate([(155,22),(172,40),(190,60),(207,32),(221,78),(239,52),(254,62),(272,35),(289,27),(306,17)]):
        y=base-6+2*math.sin(i)
        trees.append(((x,y),(x+h*.016,y-h),(x,base+h+5),(x,base),i))
    shore=[(-10,base-3),(75,base-4),(128,base-6),(164,base-4),(210,base-8),(256,base-9),(320,base-5),(354,base-2),(375,base)]
    toe=[(x,base+0.8*math.sin(x)) for x,y in shore]
    ridge=[(-50,270),(150,269),(230,261),(322,265),(427,248),(513,254),(577,229),(596,233),(680,192),(702,195),(755,147),(778,156),(795,136),(859,180),(905,175),(961,217),(1060,221)]
    return trees,shore,toe,ridge,base-13
