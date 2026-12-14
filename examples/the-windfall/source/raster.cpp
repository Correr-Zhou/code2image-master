// Orthographic/perspective triangle coverage. Linear interpolation is adequate on
// the small facets used here. xyz is in screen space and camera depth units.
#include <cmath>
#include <algorithm>
extern "C" void draw(int width,int height,int count,int perspective,const float* xyz,float* depth,int* which,float* weights) {
 for(int tri=0;tri<count;tri++) {
  const float *a=xyz+9*tri,*b=a+3,*c=b+3;
  if (a[2]<0.01 || b[2]<0.01 || c[2]<0.01) continue;
  int x0=std::max(0,(int)std::floor(std::min({a[0],b[0],c[0]}))),x1=std::min(width-1,(int)std::ceil(std::max({a[0],b[0],c[0]})));
  int y0=std::max(0,(int)std::floor(std::min({a[1],b[1],c[1]}))),y1=std::min(height-1,(int)std::ceil(std::max({a[1],b[1],c[1]})));
  float dx=b[0]-a[0],dy=b[1]-a[1],ex=c[0]-a[0],ey=c[1]-a[1],den=dx*ey-ex*dy;
  if (fabs(den)<.000001f) continue;
  for(int y=y0;y<=y1;y++) for (int x=x0;x<=x1;x++) {
    float u=((x+.5f-a[0])*ey-(y+.5f-a[1])*ex)/den, v=(dx*(y+.5f-a[1])-dy*(x+.5f-a[0]))/den;
    if(u<0 || v<0 || u+v>1) continue;
    float z=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2]); int i=y*width+x;
    if(perspective) {
      float iz=(1-u-v)/a[2]+u/b[2]+v/c[2]; z=1/iz;
      u=u*z/b[2];v=v*z/c[2];
    }
    if(z<depth[i]) {depth[i]=z;which[i]=tri;weights[2*i]=u;weights[2*i+1]=v;}
  }
 }
}
