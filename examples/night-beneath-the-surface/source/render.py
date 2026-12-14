"""Original procedural ink plate. Run with Python 3.10+ from any directory."""
import argparse
import json
from pathlib import Path
import numpy as np
from PIL import Image,PngImagePlugin
from plate import Plate,print_dots
from composition import PlateScene,chosen_camera
from stone import draw_stone,habitats,capsules
from moth import draw_moth

def render(params,destination):
    s=PlateScene()
    c=chosen_camera(s,params)
    s.bank(c,params['turn_degrees'],params['roll_degrees'])
    p=Plate(params['scale'],params['canvas'])
    r=np.random.SeedSequence(params['seed']).spawn(4)
    draw_stone(p,s,c,np.random.default_rng(r[0]))
    habitats(p,s,c,np.random.default_rng(r[1]))
    capsules(p,s,c,np.random.default_rng(r[2]))
    draw_moth(p,s,c,np.random.default_rng(r[3]))
    rgb=print_dots(p,params)
    info=PngImagePlugin.PngInfo()
    info.add_itxt('Title',params['title'])
    Image.fromarray(rgb).save(destination,pnginfo=info,dpi=(300,300))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--params',type=Path,default=Path(__file__).with_name('parameters.json'))
    parser.add_argument('--output',type=Path,default=Path('final.png'))
    args=parser.parse_args()
    render(json.loads(args.params.read_text(encoding='utf-8')),args.output)
