"""Draw The Lost Mitten at publication size from the native cut-paper contours."""
import argparse,json
from pathlib import Path
from PIL.PngImagePlugin import PngInfo
from geometry import Camera
from paper import Paper
from scene import bench
from room import room
from people import child,adult
from lost import basket,mitten

def render(output,construction=False):
    params=json.loads(Path(__file__).with_name('parameters.json').read_text())
    w,h=params['canvas']; assert w*9==h*16
    g=Paper(Camera(**params['camera']),960 if construction else w,params,not construction)
    room(g)
    adult(g)
    bench(g)
    basket(g)
    child(g)
    mitten(g)
    info=PngInfo(); info.add_text('Title',params['title'])
    info.add_text('Medium','Original code-drawn cut and torn paper collage')
    g.im.save(output,pnginfo=info,compress_level=6)

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('output',nargs='?',default='final.png')
    a.add_argument('--construction',action='store_true',help='make the reduced flat-color construction')
    args=a.parse_args();render(args.output,args.construction)
