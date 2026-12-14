"""Small SVG pen nibs. Width is expressed at the width-1000 design scale."""
from math import hypot
def nib(g,chain,width,ink='#fff'):
 if len(chain)<2:return
 left=[];right=[]
 for k,(x,y) in enumerate(chain):
  x0,y0=chain[max(0,k-1)];x1,y1=chain[min(len(chain)-1,k+1)]
  dx,dy=x1-x0,y1-y0;l=max(.001,hypot(dx,dy));t=k/(len(chain)-1)
  r=width*(.08+.9*(4*t*(1-t))**.65)/2
  left.append((x-dy*r/l,y+dx*r/l));right.append((x+dy*r/l,y-dx*r/l))
 g.poly(left+right[::-1],ink)
def sliver(g,a,b,w,ink='#fff',sag=.0):
 x,y=a;u,v=b;length=max(.001,hypot(u-x,v-y));nx,ny=-(v-y)/length,(u-x)/length
 pts=[(x+(u-x)*t+sag*4*t*(1-t)*nx,y+(v-y)*t+sag*4*t*(1-t)*ny) for t in (0,.17,.46,.72,1)]
 nib(g,pts,w,ink)
