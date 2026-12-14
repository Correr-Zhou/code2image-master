// Orthographic triangle scan converter. The attributes are interpolated only
// at the nearest visible surface. The light uses the same rasterization rule.
#include <algorithm>
#include <cmath>
extern "C" void raster(const float* v,const int* f,int count,int w,int h,
                       float* depth,float* data,int channels){
 for(int i=0;i<count;i++){
  const float *a=v+10*f[3*i],*b=v+10*f[3*i+1],*c=v+10*f[3*i+2];
  float bx=b[0]-a[0], by=b[1]-a[1], cx=c[0]-a[0], cy=c[1]-a[1];
  float det=bx*cy-by*cx;
  if(std::abs(det)<0.0000001f) continue;
  int x0=std::max(0,(int)std::ceil(std::min({a[0],b[0],c[0]})));
  int x1=std::min(w-1,(int)std::floor(std::max({a[0],b[0],c[0]})));
  int y0=std::max(0,(int)std::ceil(std::min({a[1],b[1],c[1]})));
  int y1=std::min(h-1,(int)std::floor(std::max({a[1],b[1],c[1]})));
  for(int y=y0;y<=y1;y++) for(int x=x0;x<=x1;x++){
   float q=x-a[0],r=y-a[1],u=(q*cy-r*cx)/det,t=(bx*r-by*q)/det,s=1-u-t;
   if(u < -1e-5f || t < -1e-5f || s < -1e-5f) continue;
   int p=y*w+x;
   float z=s*a[2]+u*b[2]+t*c[2];
   if(z<=depth[p]) continue;
   depth[p]=z;
   for(int k=0;k<channels;k++)data[p*channels+k]=s*a[k+3]+u*b[k+3]+t*c[k+3];
  }
 }
}
