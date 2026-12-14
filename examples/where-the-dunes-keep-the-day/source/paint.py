"""Where the Dunes Keep the Day. Original native pastel drawing."""
import argparse, json
from pathlib import Path
from PIL import Image
from PIL.PngImagePlugin import PngInfo
import numpy as np
import scene, shoulder, land
from construction import draw_flat,layout,fox_projection
import atmosphere,marram,vulpes,pigment

def paint(param,construction=False):
    shoulder.apply()
    w,h=param['size']
    cam=scene.Camera(**param['camera'])
    if construction:
        im,dep,_,_=land.lay_in(cam,w,h,param['palette'])
        return draw_flat(im,dep,cam,param)
    # Large colour fields are rubbed in at half size. All dry marks and all native
    # figure/plant contours are made at publication size over that underpainting.
    sw,sh=w//2,h//2
    base,small_depth,coords,warm=land.lay_in(cam,sw,sh,param['palette'])
    base,crest=atmosphere.masses(base,cam,small_depth,coords,warm,param['palette'],param['seed'])
    im=base.resize((w,h),Image.Resampling.BICUBIC)
    atmosphere.texture(im,small_depth,cam,warm,crest,param['seed'],param['pastel_pressure'])
    depth=np.asarray(Image.fromarray(small_depth).resize((w,h),Image.Resampling.NEAREST))
    projection=fox_projection(cam,w,h,param['fox'])
    groups=list(layout(cam,w,h,depth,param))
    sand_image=im.copy()
    marram.ground_strokes(im,[g for kind,g in groups if kind=='grass'],projection)
    for kind,group in groups:
        if kind=='fox':
            vulpes.draw(im,projection,param)
        else:
            marram.draw_tussock(im,group,param,sand_image)
    return pigment.finish(im,param['seed']+93,param['paper_tooth'])

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',default='final.png')
    parser.add_argument('--parameters',default=str(Path(__file__).with_name('parameters.json')))
    parser.add_argument('--construction',action='store_true')
    parser.add_argument('--width',type=int)
    args=parser.parse_args()
    param=json.loads(Path(args.parameters).read_text())
    if args.width: param['size']=[args.width,round(args.width*9/16)]
    im=paint(param,args.construction)
    meta=PngInfo();meta.add_text('Title',param['title']);meta.add_text('Medium','Procedural soft pastel on toned paper')
    im.save(args.output,pnginfo=meta)
if __name__=='__main__':main()
