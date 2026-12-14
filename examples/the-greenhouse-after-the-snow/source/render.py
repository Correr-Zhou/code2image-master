"""Render the selected painting from the editable drawing and picture controls."""
from pathlib import Path
import argparse,json
from greenhouse import draw
parser=argparse.ArgumentParser()
parser.add_argument('--output',default='render.png')
parser.add_argument('--parameters',default=str(Path(__file__).with_name('parameters.json')))
args=parser.parse_args()
p=json.loads(Path(args.parameters).read_text())
im,_=draw(p['width'],p['camera'],p['reorganized_bench'],p['formal_wax'],p['final_repairs'],p['wax_seed'],p['exposed_rebate'],trestle=p['splayed_foot'],floor_wash=p['floor_light'])
im.save(args.output)
