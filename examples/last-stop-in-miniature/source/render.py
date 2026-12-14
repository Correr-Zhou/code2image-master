"""Build and photograph the native scene. Usage: python render.py [output.png]."""
import argparse,json,os,subprocess,tempfile,math
from pathlib import Path
import numpy as np
from PIL import Image,PngImagePlugin
import cv2
import model
import geometry as g

def camera(p):
    c=p['camera'];az,el=np.deg2rad([c['azimuth_deg'],c['elevation_deg']])
    direction=np.array([math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)])
    aim=np.array(c['target_m']);origin=aim+c['distance_m']*direction
    return origin,aim,direction

def photograph(rgb,z,p,w,h):
    origin,_,axis=camera(p);focus=(origin-np.array(p['focus_point_m']))@axis
    # Filter Monte Carlo light variation while preserving silhouettes and painted joints.
    srgb=np.clip(np.power(np.maximum(rgb,0),1/2.2),0,2).astype('float32')
    srgb=cv2.bilateralFilter(srgb,5,.071,2.1)
    rgb=np.power(srgb,2.2)
    # Thin-lens circle of confusion. Units below convert 1:scale prototype space
    # to millimetres at the model. Exposure is integrated over a camera-facing plane.
    scale=p['model_scale'];f=36*(p['camera']['distance_m']/p['camera']['frame_width_m'])
    focus_mm=1000*focus/scale;zmm=1000*z/scale
    coc=(f*f*np.abs(zmm-focus_mm)/(np.maximum(1,zmm)*(focus_mm-f)))/36*w/3.5
    sigma=np.minimum(w/155,coc*.33*p['lens_blur']).astype('float32')
    # Depth-aware normalized gathers keep the distant ground out of the sharp car.
    softened=rgb.copy()
    last=0.;prev=rgb
    for r in [w/1900,w/850,w/380,w/175,w/100]:
        if r<.20:continue
        gauss=cv2.GaussianBlur(rgb,(0,0),r)
        weight=np.clip((sigma-last)/(r-last),0,1)[...,None]
        softened+=weight*(gauss-prev)
        prev=gauss;last=r
    glow=np.maximum(softened-1.0,0)
    bloom=cv2.GaussianBlur(glow,(0,0),w*.004)*.17+cv2.GaussianBlur(glow,(0,0),w*.013)*.065
    val=(softened+bloom)*p['exposure']
    # A gentle film shoulder retains the colour in the illuminated glass and lamps.
    val=val*(1+val/5.8)/(1+val)
    y,x=np.ogrid[-1:1:h*1j,-1:1:w*1j];vignette=1-.115*(x*x+.70*y*y)
    val=val*vignette[...,None]
    srgb=np.maximum(0,val)**(1/2.2)
    noise=np.random.default_rng(p['seed']+4).normal(0,.00155,(h,w,1))
    return Image.fromarray(np.uint8(np.clip(srgb+noise,0,1)*255+.499))
def main():
    ap=argparse.ArgumentParser();ap.add_argument('output',nargs='?',default='final.png');ap.add_argument('--width',type=int);ap.add_argument('--construction',action='store_true');ap.add_argument('--samples',type=int);a=ap.parse_args()
    p=model.P;w=a.width or p['width'];h=round(w*p['height']/p['width']);ss=a.samples or p['samples']
    model.draw(not a.construction)
    origin,aim,_=camera(p)
    with tempfile.TemporaryDirectory(prefix='last-stop-') as scratch:
        tmp=Path(scratch);mesh=tmp/'mesh';cfg=tmp/'camera';exe=tmp/'trace';c=tmp/'color';z=tmp/'depth'
        with mesh.open('wb') as stream:g.triangles.tofile(stream)
        def line(*args):return ' '.join(str(v) for v in args)+'\n'
        with cfg.open('w') as fp:
            fp.write(line(len(g.materials)))
            for m in g.materials:fp.write(line(*m))
            fp.write(line(len(g.lights)))
            for point,energy,size in g.lights:fp.write(line(*point,*energy,size))
            fp.write(line(w,h,ss,*origin,*aim,p['camera']['frame_width_m'],p['model_lights']))
        subprocess.run(['g++','-std=c++17','-O3','-fopenmp',str(Path(__file__).with_name('trace.cpp')),'-o',exe],check=True)
        env=os.environ.copy();env.setdefault('OMP_NUM_THREADS','6')
        subprocess.run([exe,mesh,cfg,c,z],env=env,check=True)
        rgb=np.fromfile(c,'float32').reshape(h,w,3);depth=np.fromfile(z,'float32').reshape(h,w)
        image=photograph(rgb,depth,p,w,h);info=PngImagePlugin.PngInfo();info.add_text('Title',p['title'])
        image.save(a.output,pnginfo=info)
if __name__=='__main__':
    cv2.setNumThreads(1);main()
