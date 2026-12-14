"""Apply deterministic parchment and opaque-pigment surface variation to the native drawing."""
import sys
import json
import numpy as np
from PIL import Image
from pathlib import Path

def field(rng, shape, scale):
    h, w = shape
    cols, rows = max(3, w // scale), max(3, h // scale)
    samples = rng.uniform(0, 255, (rows, cols)).astype(np.uint8)
    return (np.asarray(Image.fromarray(samples).resize((w, h), Image.Resampling.BICUBIC)).astype(np.float32) - 128) / 100

def finish(flat, output, settings):
    rng = np.random.default_rng(settings['surfaceSeed'])
    a = np.asarray(Image.open(flat).convert('RGB')).astype(np.float32)
    h, w = a.shape[:2]
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    color = a.copy()
    # Isolate pale vellum from bole, lapis, vermilion and raised gold.
    support = np.clip((a[:,:,2] - 120)/50, 0, 1) * np.clip((a[:,:,0]-183)/38,0,1)
    coarse = field(rng,(h,w),165)*3.8 + field(rng,(h,w),50)*2.15
    pores = field(rng,(h,w),5)*1.45 + rng.normal(0,1.55,(h,w))
    skin = coarse + field(rng,(h,w),420)*3.3 + pores
    fore_edge = np.minimum(np.minimum(x,w-1-x)/34,np.minimum(y,h-1-y)/34)
    snuff = np.maximum(1-fore_edge,0)**2*(1+field(rng,(h,w),18)*.4)
    skin -= snuff*8.2
    pigments = field(rng,(h,w),38)*1.8 + pores*.72
    warm = settings['surfaceStrength']*(skin*support + pigments*(1-support))
    for c, k in enumerate((.83,1,1.04)):
        color[:,:,c] += k*warm
    Image.fromarray(np.clip(np.rint(color),0,255).astype('uint8')).save(output,compress_level=9)
if __name__ == '__main__':
    finish(sys.argv[1],sys.argv[2],json.loads(Path(sys.argv[3]).read_text()))
