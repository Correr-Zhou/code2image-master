// A compact two-sided diffuse-paper ray tracer. All distances are scene units.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <vector>
struct V {
    float x=0,y=0,z=0;
    float operator[](int i) const { return i==0?x:(i==1?y:z); }
};
V operator+(V a,V b){return {a.x+b.x,a.y+b.y,a.z+b.z};}
V operator-(V a,V b){return {a.x-b.x,a.y-b.y,a.z-b.z};}
V operator*(V a,float k){return {a.x*k,a.y*k,a.z*k};}
float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
V unit(V a){return a*(1.f/std::sqrt(dot(a,a)+1e-30f));}
std::istream& operator>>(std::istream& s,V& v){return s>>v.x>>v.y>>v.z;}
V minv(V a,V b){return {std::min(a.x,b.x),std::min(a.y,b.y),std::min(a.z,b.z)};}
V maxv(V a,V b){return {std::max(a.x,b.x),std::max(a.y,b.y),std::max(a.z,b.z)};}
struct Triangle { V a,e,f,n,c,lo,hi,center; int id; int smooth=0; V na,nb,nc; };
struct Node {V lo,hi; int left=-1,right=-1,start=0,end=0;};
std::vector<Triangle> polygons;
std::vector<Node> tree;
int divide(int l,int r){
    Node n; n.lo={1e8,1e8,1e8}; n.hi=n.lo*-1;
    V low=n.lo,high=n.hi;
    for(int i=l;i<r;++i){
        const auto& t=polygons[i];
        n.lo=minv(n.lo,t.lo); n.hi=maxv(n.hi,t.hi);
        low=minv(low,t.center);high=maxv(high,t.center);
    }
    int index=tree.size(); tree.push_back(n);
    if(r-l<=5) {tree[index].start=l;tree[index].end=r; return index;}
    V d=high-low;
    int k=d.x>d.y?(d.x>d.z?0:2):(d.y>d.z?1:2);
    int m=(l+r)/2;
    std::nth_element(polygons.begin()+l,polygons.begin()+m,polygons.begin()+r,[k](auto& a,auto& b){return a.center[k]<b.center[k];});
    int a=divide(l,m),b=divide(m,r); tree[index].left=a; tree[index].right=b;
    return index;
}
struct Ray {V p,d,inv;};
Ray ray(V p,V d){return {p,d,{1.f/(d.x+1e-30f),1.f/(d.y+1e-30f),1.f/(d.z+1e-30f)}};}
bool box(const Node& n,const Ray& r,float end){
    float start=0;
    for(int i=0;i<3;i++){
        float a=(n.lo[i]-r.p[i])*r.inv[i],b=(n.hi[i]-r.p[i])*r.inv[i];
        start=std::max(start,std::min(a,b));end=std::min(end,std::max(a,b));
    }
    return start<=end+.000002f;
}
int hit(const Ray& r,float& near,bool any=false){
    int stack[96]={0},count=1,found=-1;
    while(count){
        auto& n=tree[stack[--count]];
        if(!box(n,r,near))continue;
        if(n.left>=0){stack[count++]=n.right;stack[count++]=n.left;continue;}
        for(int i=n.start;i<n.end;++i){
            const auto& t=polygons[i]; V p=cross(r.d,t.f);
            float det=dot(t.e,p);
            if(fabsf(det)<1e-10f)continue;
            V v=r.p-t.a;float u=dot(v,p)/det;if(u<0||u>1)continue;
            V q=cross(v,t.e);float w=dot(r.d,q)/det;if(w<0||u+w>1)continue;
            float d=dot(t.f,q)/det;
            if(d>.00005f && d<near){near=d;found=i;if(any)return i;}
        }
    }
    return found;
}
uint32_t hash32(uint32_t x){x^=x>>16;x*=0x7feb352dU;x^=x>>15;x*=0x846ca68bU;return x^(x>>16);}
float rand01(uint32_t x){return (hash32(x)>>8)*(1.f/16777216.f);}
float wave(float x){return x-std::floor(x);}
const float PI=3.14159265359f;
float noise(V p){
    int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);
    float fx=wave(p.x),fy=wave(p.y),fz=wave(p.z);
    fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);fz=fz*fz*(3-2*fz);
    float v=0;
    for(int a=0;a<2;++a)for(int b=0;b<2;++b)for(int c=0;c<2;++c)
        v+=rand01((uint32_t(x+a)*73856093U)^(uint32_t(y+b)*19349663U)^(uint32_t(z+c)*83492791U))*(a?fx:1-fx)*(b?fy:1-fy)*(c?fz:1-fz);
    return v-.5f;
}
int main(int argc,char** argv){
    if(argc!=4)return 2;
    std::ifstream in(argv[1]);int width,height,samples,grain;
    float extent,camDistance,lightSize; V viewing,target,light;
    in>>width>>height>>samples>>grain>>viewing>>target>>extent>>camDistance>>light>>lightSize;
    V a,b,c,col;int id;
    int smooth;
    while(in>>id>>col>>a>>b>>c>>smooth){
        auto low=minv(minv(a,b),c),high=maxv(maxv(a,b),c);
        polygons.push_back({a,b-a,c-a,unit(cross(b-a,c-a)),col,low,high,(a+b+c)*(1.f/3),id,smooth});
        if(smooth){auto& t=polygons.back();in>>t.na>>t.nb>>t.nc;}
    }
    divide(0,polygons.size());
    V forward=unit(viewing)*-1,right=unit(cross(forward,{0,0,1})),up=cross(right,forward);
    V eye=target-forward*camDistance; light=unit(light);
    V lx=unit(cross(light,{0,0,1})),ly=cross(light,lx);
    std::vector<unsigned char> rgb(width*height*3),ids(width*height);
    #pragma omp parallel for schedule(dynamic,4)
    for(int y=0;y<height;y++)for(int x=0;x<width;x++){
        int pix=y*width+x,aa=samples>12?4:1;V sum={};int object=0;
        for(int k=0;k<aa;k++){
            float jx=aa==1?.5f:std::array<float,4>{.125f,.625f,.875f,.375f}[k];
            float jy=aa==1?.5f:std::array<float,4>{.375f,.125f,.625f,.875f}[k];
            V frame=target+right*((x+jx-width*.5f)*extent/width)+up*((height*.5f-y-jy)*extent/width);
            Ray primary=ray(eye,unit(frame-eye));float dist=1e6f;
            int idx=hit(primary,dist);
            if(idx<0){sum=sum+V{.78f,.82f,.83f};continue;}
            auto& t=polygons[idx];object=t.id;
            V p=eye+primary.d*dist,n=dot(t.n,primary.d)<0?t.n:t.n*-1;
            V o=p+n*.00008f;
            if(t.smooth){
                V face=cross(t.e,t.f),q=p-t.a;
                float invArea=1.f/dot(face,face);
                float u=dot(cross(q,t.f),face)*invArea;
                float v=dot(cross(t.e,q),face)*invArea;
                V normal=unit(t.na*(1-u-v)+t.nb*u+t.nc*v);
                n=dot(normal,n)<0?normal*-1:normal;
            }
            V tangent=unit(cross(n,fabsf(n.z)<.8f?V{0,0,1}:V{0,1,0})),bi=cross(n,tangent);
            float direct=0,dome=0;
            int rays=std::max(2,samples/aa);
            float seed1=rand01(pix*19+k*1543),seed2=rand01(pix*71+k*1799);
            for(int s=0;s<rays;s++){
                float r=sqrtf((s+.5f)/rays),theta=2*PI*wave(seed1+s*.61803399f);
                V l=unit(light+(lx*cosf(theta)+ly*sinf(theta))*(r*lightSize));
                float cosine=std::max(0.f,dot(n,l)),far=75;
                if(cosine>0&&hit(ray(o,l),far,true)<0)direct+=cosine;
                float phi=2*PI*wave(s*.61803399f+seed2);
                V sky=tangent*(r*cosf(phi))+bi*(r*sinf(phi))+n*sqrtf(1-r*r);
                far=12;int blocker=hit(ray(o,sky),far);
                float freeSky=blocker<0?1.f:.09f+.6f*(1-expf(-far*.7f));
                dome+=freeSky*(.58f+.42f*std::max(0.f,sky.z));
            }
            float value=.095f+.49f*dome/rays+.77f*direct/rays;
            if(grain&&object!=1){
                V fiber={p.x*35+p.y*24,p.y*145-p.x*62,p.z*94};
                value*=1+.045f*noise(p*3)+.07f*noise(fiber)+.055f*noise(p*138);
            }
            // A cooler hemispheric fill survives on the unlit faces.
            V color={t.c.x*value,t.c.y*(value+.004f),t.c.z*(value+.014f)};
            sum=sum+color;
        }
        for(int ch=0;ch<3;++ch){
            float v=std::max(0.f,sum[ch]/aa),srgb=v<=.0031308f?v*12.92f:1.055f*powf(v,1.f/2.4f)-.055f;
            rgb[3*pix+ch]=static_cast<unsigned char>(std::clamp(srgb*255+.5f,0.f,255.f));
        }
        ids[pix]=object;
    }
    std::ofstream(argv[2],std::ios::binary).write((char*)rgb.data(),rgb.size());
    std::ofstream(argv[3],std::ios::binary).write((char*)ids.data(),ids.size());
}
