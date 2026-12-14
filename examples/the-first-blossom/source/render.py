"""Render the authored clay relief at its native camera."""
from pathlib import Path
import argparse,json
import numpy as np
from geometry import Relief,curve
from fracture import broken_end
from shading import project_image,glaze

def build(params,scale):
    scene=Relief(scale)
    for index,points in enumerate(params['boughs']): scene.bough(points,index,detail=True)
    for knot in params['knots']: scene.knot(*knot)
    axes=[curve(points)[:2] for points in params['boughs']]
    for x,y,r,angle,branch in params['buds']:
        path,radii=axes[branch]
        nearest=int(np.argmin((path[:,0]-x)**2+(path[:,1]-y)**2))
        scene.budshape(path[nearest],r,angle,radii[nearest])
    scene.flower(*params['flower'])
    broken_end(scene,params['boughs'][0])
    return scene

def main():
    arg=argparse.ArgumentParser()
    arg.add_argument('--output',default='rendered.png');arg.add_argument('--width',type=int)
    arg.add_argument('--parameters',default=str(Path(__file__).with_name('parameters.json')))
    arg.add_argument('--construction',action='store_true')
    args=arg.parse_args();p=json.loads(Path(args.parameters).read_text())
    w=args.width or p['width'];sc=min(p['geometry_density'],w/1000*1.11)
    scene=build(p,sc);rgb,h=glaze(scene,p,p['camera'],not args.construction)
    project_image(rgb,h,sc,p['camera'],w).save(args.output)
if __name__=='__main__':main()
