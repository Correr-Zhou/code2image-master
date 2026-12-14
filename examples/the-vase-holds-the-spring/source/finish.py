"""Condition of old silk and paint, evaluated independently of the vector motifs."""
from PIL import Image
import numpy as np
def weather(paint,amount,seed):
 im=paint.convert('RGB')
 w,h=im.size
 noise=np.random.default_rng(seed)
 def field(nx,ny):
  f=noise.normal(128,35,(ny,nx)).clip(0,255).astype('uint8')
  return (np.asarray(Image.fromarray(f).resize((w,h),Image.Resampling.BICUBIC),dtype=np.float32)-128)/35
 cloud=.51*field(10,6)+.29*field(29,18)+.20*field(91,52)
 grain=field(max(w//6,1),max(h//6,1))
 flecks=noise.normal(0,1,(h,w)).astype('float32')
 yy,xx=np.ogrid[:h,:w]; x=xx.astype('float32')/w;y=yy.astype('float32')/h
 # Slightly wandering warp/weft, fine threads and alternating fiber thickness.
 warp=np.sin(xx*2.87+cloud*.64);weft=np.sin(yy*2.51+grain*.22)
 p=np.asarray(im,dtype=np.float32);r,g,b=p[:,:,0],p[:,:,1],p[:,:,2]
 # Select paint by chromatic character, protecting cobalt, outline ink, and bare support.
 rose=np.clip((r-g-34)/51,0,1)*np.clip((b-g+29)/46,0,1)
 green=np.clip((g-r+4)/37,0,1)*np.clip((g-b+7)/35,0,1)
 ochre=np.clip((r-g-47)/47,0,1)*np.clip((g-b-39)/34,0,1)
 local=np.minimum(1,.69*np.exp(-((x-.26)/.096)**2-((y-.27)/.21)**2)+.89*np.exp(-((x-.73)/.117)**2-((y-.50)/.26)**2)+.87*np.exp(-((x-.48)/.065)**2-((y-.46)/.115)**2))
 disturbed=np.clip(.62+cloud*.23+grain*.22,0,1.17)
 transfer=(.06+.76*local)*(.84*rose+.47*green+.51*ochre)*disturbed*amount
 support=np.stack([204+cloud*3.5,184+cloud*3.0,146+cloud*2.6],axis=2)
 # A pair of small handling losses interrupt the white-lead lips on the foremost rose.
 # At the lip the silk shows warm. Within the rouge the colored deposit grows thinner
 # in adjoining irregular patches, exposing small hills of the silk thread.
 crown=np.maximum(np.exp(-((x-.258)/.018)**2-((y-.173)/.016)**2),.92*np.exp(-((x-.289)/.017)**2-((y-.197)/.012)**2))
 patches=np.clip(.73+.41*cloud+.21*grain+.17*weft,0,1.25)
 lip=np.clip((r-185)/44,0,1)*np.clip((r-g-7)/33,0,1)
 loss=np.minimum(.83,crown*patches*(.71*lip+.40*rose)*amount)
 transfer=1-(1-transfer)*(1-loss)
 p=p+(support-p)*np.minimum(.89,transfer)[:,:,None]
 warmth=3.9*cloud+1.55*grain+1.65*flecks+1.65*warp+1.1*weft
 surface=np.clip((g+20)/180,.26,1.07)
 p+=warmth[:,:,None]*surface[:,:,None]*np.array([1.,.9,.73],dtype=np.float32)*amount
 # Old silk has scattered pale nubs where the threads have worn bare.
 nubs=(np.maximum(0,grain-1.08)*np.maximum(0,flecks-.76)*2.75).clip(0,6)*amount
 p+=nubs[:,:,None]*np.array([1,.94,.78],dtype=np.float32)
 return Image.fromarray(np.uint8(np.clip(p,0,255)))
