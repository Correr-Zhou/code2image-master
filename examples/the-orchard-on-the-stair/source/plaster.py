"""Tint pigment into a seeded, nonuniform ground and locally expose lime aggregate."""
import numpy as np
from PIL import Image,ImageFilter
def finish(image,seed,strength):
    rng=np.random.default_rng(seed); w,h=image.size
    def field(width,height,smooth=Image.Resampling.BICUBIC):
        sample=rng.normal(127,34,(height,width)).clip(0,255).astype('uint8')
        return (np.asarray(Image.fromarray(sample).resize((w,h),smooth),dtype='float32')-127)/34
    big=field(14,8);cloud=field(79,48);chalk=field(307,181);speck=field(max(2,w//3),max(2,h//3))
    # Each field is continuous across the giornate. Absorption varies with local pigment.
    coarse=(big*2.7+cloud*2.2+chalk*1.55+speck*.85)
    grain=rng.normal(0,1.7,(h,w)).astype('float32')
    pixels=np.asarray(image.convert('RGB'),dtype='float32')
    y,x=np.ogrid[:h,:w];x=x/w;y=y/h
    lime=np.exp(-((x-.865)/.118)**2-((y-.145)/.14)**2).astype('float32')
    lime+=.62*np.exp(-((x-.10)/.108)**2-((y-.86)/.14)**2).astype('float32')
    lime+=.38*np.exp(-((x-.415)/.08)**2-((y-.51)/.14)**2).astype('float32')
    deposits=np.clip((.6*big+.8*cloud+1.25*chalk+speck*.65-.7)*lime,0,1.8)*.077*strength
    pores=np.maximum(0,-speck-grain*.23-1.95)*lime*5.2
    noise=(coarse+grain-pores)*strength
    for c in range(3):
        p=pixels[:,:,c]; p+=noise*(.94+(.057*c)) + cloud*(.35-.29*c)
        p+=(np.array([227,212,179])[c]-p)*deposits
    return Image.fromarray(np.clip(pixels,0,255).astype('uint8'))
