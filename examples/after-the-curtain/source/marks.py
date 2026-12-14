"""Charcoal marks, curved silhouettes and lifted planes on a single value drawing."""
import math
import numpy as np
import cv2
from fontTools.svgLib.path import parse_path

class PathSampler:
    def __init__(self):
        self.points=[]
    def moveTo(self,p):
        self.points.append(p)
    def lineTo(self,p):
        self.points.append(p)
    def curveTo(self,b,c,d):
        a=np.asarray(self.points[-1]); b,c,d=map(np.array,(b,c,d))
        n=max(4,min(42,int((np.linalg.norm(b-a)+np.linalg.norm(c-b)+np.linalg.norm(d-c))*1.5)))
        for t in np.linspace(0,1,n+1)[1:]:
            self.points.append((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d)
    def qCurveTo(self,b,c):
        a=np.asarray(self.points[-1]);b,c=map(np.array,(b,c))
        self.curveTo(a+2/3*(b-a),c+2/3*(b-c),c)
    def closePath(self):pass
    def endPath(self):pass

def sample(command):
    if isinstance(command,str):
        p=PathSampler();parse_path(command,p)
        return np.array(p.points)
    return np.array(command,dtype=float)

def noise_field(rng,size,step):
    h,w=size
    a=rng.standard_normal((max(2,math.ceil(h/step)),max(2,math.ceil(w/step)))).astype('float32')
    return cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC)

def irregular(rng,xy,amplitude):
    if len(xy)<3:return xy
    span=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xy,axis=0),axis=1))]
    domain=np.arange(0,span[-1]+8,6)
    return xy+np.stack([np.interp(span,domain,rng.normal(0,amplitude,len(domain))) for _ in range(2)],axis=1)

class Paper:
    def __init__(self,params,camera):
        frame_width, frame_height = camera.frame_size
        self.params=params;self.S=params['width_px']/frame_width
        self.w=params['width_px'];self.h=round(frame_height*self.S)
        self.cam=camera;self.rng=np.random.default_rng(params['seed'])
        self.im=np.zeros((self.h,self.w),'uint8')+48
        self.rect=None
    def project(self,p):return self.cam(p)*self.S
    def stroke_px(self,xy,value,width,rough=.18):
        xy=irregular(self.rng,np.asarray(xy,float),rough*self.S)
        cv2.polylines(self.im,[np.int32(np.rint(xy*16))],False,int(np.clip(value,0,255)),max(1,round(width*self.S)),cv2.LINE_AA,shift=4)
    def line(self,pts,c,w,rough=.15):
        self.stroke_px(self.project(pts),c,w,rough)
    def fill_px(self,xy,c):
        cv2.fillPoly(self.im,[np.int32(np.rint(np.asarray(xy)*16))],int(np.clip(c,0,255)),lineType=cv2.LINE_AA,shift=4)
    def fill(self,pts,c):self.fill_px(self.project(pts),c)
    def piece(self,transform,command,value,angle=55,grain=7):
        return Region(self,transform,sample(command),value,angle,grain)
    def finish(self):
        rng=self.rng;s=self.S
        v=self.im.astype('float32')
        # Slight lateral drag in the underlying carbon breaks machine-perfect contours.
        dx=noise_field(rng,v.shape,3.1*s)*.39*s+noise_field(rng,v.shape,11*s)*.38*s
        dy=noise_field(rng,v.shape,3.2*s)*.36*s+noise_field(rng,v.shape,9*s)*.36*s
        xx,yy=np.meshgrid(np.arange(self.w,dtype='float32'),np.arange(self.h,dtype='float32'))
        v=cv2.remap(v,xx+dx,yy+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        soft=cv2.GaussianBlur(v,(0,0),1.6*s)
        v=.85*v+.15*soft
        tooth=noise_field(rng,v.shape,1.15*s)
        fiber=noise_field(rng,(max(10,int(self.h*.38)),self.w),2.2*s)
        fiber=cv2.resize(fiber,(self.w,self.h))
        powder=rng.normal(0,1,v.shape).astype('float32')
        dust=(noise_field(rng,v.shape,4.2*s)*2.8+noise_field(rng,v.shape,15*s)*2.8+
              noise_field(rng,v.shape,42*s)*2+powder*3.2)
        # Rough paper prints through varying depths of powder; its warm fibers remain in the lifts.
        load=np.clip((240-v)/160,.18,1.3)
        # Pressed carbon holds silvery tooth mainly at middle values; the sight-line to the
        # pinching fingers is rubbed with a stump. Keep the large directional passages intact.
        fx,fy=self.project([(49,-12,4.2)])[0]
        wiped=1-.56*np.exp(-((xx-fx)/(106*s))**2-((yy-fy)/(46*s))**2)
        v+=self.params['tooth']*wiped*(dust*.78*load+fiber*1.7+tooth*2.9+
                  8.5*np.maximum(tooth+.22*powder-.5,0)**1.28*(.36+np.sin(np.clip(v,0,255)*np.pi/255)*.9))
        v=np.clip(v/255,0,1)
        paper=np.array(self.params['paper_rgb'],float);black=np.array(self.params['charcoal_rgb'],float)
        rgb=black+(paper-black)*v[:,:,None]+np.array([3,.3,-3.8])*np.sin(v*np.pi)[:,:,None]
        return np.uint8(np.clip(rgb,0,255))

class Region:
    """Local value plate clipped to an authored contour. All interior strokes share its map."""
    def __init__(self,paper,transform,outline,value,angle,grain):
        self.p=paper;self.T=transform; self.r=paper.rng
        xy=irregular(self.r,paper.project(transform(outline)),.26*paper.S)
        pos=np.floor(xy.min(0)-4).astype(int);mx=np.ceil(xy.max(0)+5).astype(int)
        self.x=max(0,pos[0]);self.y=max(0,pos[1])
        self.w=max(1,min(paper.w,mx[0])-self.x);self.h=max(1,min(paper.h,mx[1])-self.y)
        self.o=np.array([self.x,self.y])
        self.mask=np.zeros((self.h,self.w),'uint8')
        cv2.fillPoly(self.mask,[np.int32(np.rint((xy-self.o)*16))],255,lineType=cv2.LINE_AA,shift=4)
        self.art=np.zeros_like(self.mask)+int(value)
        if grain:
            rad=math.radians(angle);u=np.array([math.cos(rad),math.sin(rad)])
            for _ in range(round(self.w*self.h/((paper.S**2)*7.8))):
                a=self.r.uniform([0,0],[self.w,self.h])
                d=self.r.uniform(1.3,10)*paper.S
                col=int(np.clip(value+self.r.normal(0,grain),0,255))
                cv2.line(self.art,tuple(a.astype(int)),tuple((a+u*d).astype(int)),col,max(1,round(self.r.uniform(.3,2)*paper.S)),cv2.LINE_AA)
    def pts(self,command):
        return self.p.project(self.T(sample(command)))-self.o
    def plane(self,command,c):
        q=irregular(self.r,self.pts(command),.21*self.p.S)
        cv2.fillPoly(self.art,[np.int32(np.rint(q*16))],int(c),lineType=cv2.LINE_AA,shift=4)
        return self
    def mark(self,command,c,w=.55):
        q=irregular(self.r,self.pts(command),.14*self.p.S)
        cv2.polylines(self.art,[np.int32(np.rint(q*16))],False,int(c),max(1,round(w*self.p.S)),cv2.LINE_AA,shift=4)
        return self
    def rub(self,radius=.9,amount=.6):
        blurred=cv2.GaussianBlur(self.art,(0,0),max(.2,radius*self.p.S))
        self.art=cv2.addWeighted(self.art,1-amount,blurred,amount,0)
        return self
    def hatch(self,count,angle,length,contrast=17,width=.6):
        r=self.r;s=self.p.S;rad=math.radians(angle)
        for _ in range(count):
            x,y=r.uniform(0,self.w),r.uniform(0,self.h)
            v=self.art[min(int(y),self.h-1),min(int(x),self.w-1)]
            a=rad+r.normal(0,.13);L=r.uniform(.4,1.7)*length*s
            d=np.array([math.cos(a),math.sin(a)])*L
            xy=np.array([[x,y],[x+d[0]*.48+r.normal(0,.45)*s,y+d[1]*.5],[x+d[0],y+d[1]]])
            cv2.polylines(self.art,[np.int32(np.rint(xy*16))],False,int(np.clip(v+r.normal(0,contrast),0,255)),max(1,round(width*s*r.uniform(.4,1.4))),cv2.LINE_AA,shift=4)
        return self
    def done(self):
        if self.x>=self.p.w or self.y>=self.p.h:return
        region=self.p.im[self.y:self.y+self.h,self.x:self.x+self.w]
        if region.shape!=self.mask.shape:return
        a=self.mask.astype('float32')/255
        region[:]=np.uint8(region*(1-a)+self.art*a)
