// Deterministic triangle renderer for Last Stop, in Miniature.
// Reads the modeller's temporary native triangle stream. All world coordinates
// are nominal prototype metres. Lighting, shadows and glass use the same BVH.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <numeric>
#include <vector>
using namespace std;
struct V {
    float x=0,y=0,z=0;
    float operator[](int i) const {return i==0?x:i==1?y:z;}
    V operator+(V v)const{return {x+v.x,y+v.y,z+v.z};}
    V operator-(V v)const{return {x-v.x,y-v.y,z-v.z};}
    V operator*(float a)const{return {x*a,y*a,z*a};}
    V operator*(V v)const{return {x*v.x,y*v.y,z*v.z};}
    V operator/(float a)const{return *this*(1/a);}
};
float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
V unit(V a){return a/sqrtf(max(1e-16f,dot(a,a)));}
V mix(V a,V b,float t){return a*(1-t)+b*t;}
float sat(float x){return max(0.f,min(1.f,x));}
struct Ray{V o,d,inv;Ray(V o,V d):o(o),d(d),inv{1.f/(d.x+1e-30f),1.f/(d.y+1e-30f),1.f/(d.z+1e-30f)}{}};
struct Bounds{
    V lo{1e20,1e20,1e20},hi{-1e20,-1e20,-1e20};
    void add(V a){lo={min(lo.x,a.x),min(lo.y,a.y),min(lo.z,a.z)};hi={max(hi.x,a.x),max(hi.y,a.y),max(hi.z,a.z)};}
    bool hit(const Ray &r,float t)const{
        V a=(lo-r.o)*r.inv,b=(hi-r.o)*r.inv;
        return max({min(a.x,b.x),min(a.y,b.y),min(a.z,b.z),0.f})<=min({max(a.x,b.x),max(a.y,b.y),max(a.z,b.z),t});
    }
};
struct Tri{V a,e,f,n0,n1,n2,center;int mat;};
struct Node{Bounds b;int first,count,left,right;};
struct Mat{V rgb;float gloss,shine,emission;int texture;};
struct Light{V p,power;float radius;};
struct Hit{float t,u=0,v=0;int id=-1;};
vector<Tri> tris;vector<Node> nodes;vector<int> ids;vector<Mat> mats;vector<Light> lights;
int build(int begin,int end){
    Node n{};n.first=begin;n.count=end-begin;Bounds cent;
    for(int i=begin;i<end;i++){auto &t=tris[ids[i]];n.b.add(t.a);n.b.add(t.a+t.e);n.b.add(t.a+t.f);cent.add(t.center);}
    int ix=nodes.size();nodes.push_back(n);
    if(end-begin>7){V size=cent.hi-cent.lo;int ax=size.y>size.x?1:0;if(size.z>size[ax])ax=2;
        int mid=(begin+end)/2;nth_element(ids.begin()+begin,ids.begin()+mid,ids.begin()+end,[ax](int i,int j){return tris[i].center[ax]<tris[j].center[ax];});
        int l=build(begin,mid),r=build(mid,end);nodes[ix].count=0;nodes[ix].left=l;nodes[ix].right=r;
    }
    return ix;
}
bool trace(const Ray &ray,Hit &hit,bool shadow=false){
    int stack[96],top=0;stack[top++]=0;
    while(top){
        const auto &node=nodes[stack[--top]];if(!node.b.hit(ray,hit.t))continue;
        if(!node.count){stack[top++]=node.left;stack[top++]=node.right;continue;}
        for(int k=node.first;k<node.first+node.count;k++){
            int id=ids[k];auto &t=tris[id];if(shadow&&mats[t.mat].texture==7)continue;
            V p=cross(ray.d,t.f);float det=dot(p,t.e);if(fabsf(det)<1e-10f)continue;
            V d=ray.o-t.a;float inv=1.f/det,u=dot(d,p)*inv;if(u<0||u>1)continue;
            V q=cross(d,t.e);float v=dot(ray.d,q)*inv;if(v<0||u+v>1)continue;
            float z=dot(t.f,q)*inv;if(z<.0003||z>=hit.t)continue;
            hit={z,u,v,id};if(shadow)return true;
        }
    }
    return hit.id>=0;
}
unsigned hash32(unsigned u){u^=u>>16;u*=0x7feb352d;u^=u>>15;u*=0x846ca68b;return u^(u>>16);}
float rnd(unsigned &s){s=1664525*s+1013904223;return (s>>8)*(1.f/16777216);}
float hn(int x,int y,int z){return float(hash32(unsigned(x)*19349663u^unsigned(y)*73856093u^unsigned(z)*83492791u)>>8)/16777216;}
float noise(V p){
    int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);V f=p-V{float(x),float(y),float(z)};
    float a=f.x*f.x*(3-2*f.x),b=f.y*f.y*(3-2*f.y),c=f.z*f.z*(3-2*f.z);
    auto lerp=[](float l,float r,float t){return l+(r-l)*t;};
    float v[2];for(int k=0;k<2;k++)v[k]=lerp(lerp(hn(x,y,z+k),hn(x+1,y,z+k),a),lerp(hn(x,y+1,z+k),hn(x+1,y+1,z+k),a),b);
    return lerp(v[0],v[1],c);
}
V color(const Mat&m,V p,V n){
    float v=1;
    switch(m.texture){
        case 1:{ // walnut and varnished longitudinal wood
            float wave=noise({p.x*.41f,p.y*3,p.z*4});
            float g=noise({p.x*1.2f,(p.y+wave*.1f)*26,(p.z+.06f*wave)*43});
            v=.67f+.41f*g+.16f*wave+.13f*sinf((p.z*81+p.y*37)+wave*7);
            break;}
        case 2: // cast stone and sand
            v=.74f+.28f*noise(p*4)+.20f*noise(p*123);break;
        case 3: // painted sheet, subtle scuffed enamel
            v=.90f+.12f*noise(p*3)+.05f*noise(p*88);break;
        case 4: // soil, mixed ballast and flock
            v=.57f+.5f*noise(p*2.2f)+.39f*noise(p*50);break;
        case 5: // aged metal
            v=.73f+.30f*noise(p*9)+.14f*noise(p*130);break;
        case 6: // tarred roof felt or woven sheet
            v=.82f+.16f*noise(p*5)+.06f*sinf(p.y*180)+.07f*noise(p*106);break;
    }
    return m.rgb*v;
}
V hemisphere(V n,unsigned &rng){
    float a=6.2831853f*rnd(rng),v=rnd(rng),r=sqrtf(v);
    V t=unit(cross(n,fabs(n.z)>.8?V{1,0,0}:V{0,0,1})),b=cross(n,t);
    return t*(r*cosf(a))+b*(r*sinf(a))+n*sqrtf(1-v);
}
V sky(V d){float h=sat(.5f+.5f*d.z);return mix({.14,.115,.12},{.36,.46,.59},h);}
V key=unit({-.45,-.8,.95}),rim=unit({.48,.8,.52});float intensity=1;
V shade(const Ray& ray,Hit h,unsigned &rng,int level){
    auto&t=tris[h.id];auto&m=mats[t.mat];V P=ray.o+ray.d*h.t,N=unit(t.n0*(1-h.u-h.v)+t.n1*h.u+t.n2*h.v);
    if(dot(N,ray.d)>0)N=N*-1;V O=P+N*.0012f;
    if(m.texture==7&&level<3){ // thin glazing, transmitted cabin with grazing reflection
        Ray trans(P+ray.d*.003f,ray.d);Hit next{140};V through={.12,.13,.14};
        if(trace(trans,next))through=shade(trans,next,rng,level+1);
        V R=ray.d-N*(2*dot(ray.d,N));float f=.115f+.65f*powf(1-sat(-dot(ray.d,N)),5);
        V reflected=sky(R)*(.72f+.95f*powf(sat(dot(R,rim)),12));
        // The sky and actual tram-side surroundings reflect in thin coach glazing.
        if(level==0){
            Ray mirror(P+N*.003f,R);Hit echo{110};
            if(trace(mirror,echo))reflected=mix(reflected,shade(mirror,echo,rng,2),.60f);
        }
        return mix(through*V{.90,.95,.943},reflected,f)+V{.003,.005,.007};
    }
    V base=color(m,P,N);
    if(m.emission>1)return base*m.emission;
    bool floor=m.texture==8;float ao=0;
    for(int i=0;i<2;i++){
        float range=floor?4.4f:1.92f;Hit occ{range};
        trace(Ray(O,hemisphere(N,rng)),occ,true);
        ao+=occ.id<0?1:sat(occ.t/range);
    }
    ao=.24f+.76f*ao*.5f;
    float up=sat(N.z*.5f+.5f);
    V diffuse=mix({.12,.12,.145},{.34,.42,.64},up)*ao;
    V spec={};V Vw=ray.d*-1;
    auto direct=[&](V L,V power,float range,float size){
        float nd=dot(N,L);if(nd<=0)return;
        V samp=unit(L+hemisphere(L,rng)*size);
        Hit blocker{range};if(trace(Ray(O,samp),blocker,true))return;
        diffuse=diffuse+power*nd;
        float hn=sat(dot(N,unit(samp+Vw)));
        spec=spec+power*(m.gloss*powf(hn,m.shine)*nd);
    };
    direct(key,{.51,.61,.85},100,.26f);
    direct(rim,{1.13,.675,.39},100,.18f);
    for(auto &light:lights){
        V to=light.p-P;float dd=dot(to,to);if(dd>64)continue;
        float dis=sqrtf(dd);direct(to/dis,light.power*(intensity/(.13f+dd)),max(.001f,dis-light.radius),light.radius/max(.1f,dis));
    }
    if(floor){
        float u=expf(-.018f*(P.x*P.x+.78f*P.y*P.y));
        V background=mix({.024,.035,.068},{.074,.090,.133},u);
        // Blue-hour studio sweep: a low, broad warm reflection on the distant right.
        float evening=expf(-.0017f*((P.x-18)*(P.x-18)+.62f*(P.y-22)*(P.y-22)));
        return background*(diffuse*.67f+V{.21,.21,.21})+V{.055,.021,.017}*evening;
    }
    V R=ray.d-N*(2*dot(ray.d,N));
    return base*(diffuse+V{m.emission,m.emission*.86f,m.emission*.64f})+spec+sky(R)*(m.gloss*.055f*ao);
}
int main(int argc,char**argv){
    if(argc!=5)return 1;ifstream bin(argv[1],ios::binary),cfg(argv[2]);
    int nm;cfg>>nm;
    for(int i=0;i<nm;i++){Mat m;cfg>>m.rgb.x>>m.rgb.y>>m.rgb.z>>m.gloss>>m.shine>>m.emission>>m.texture;mats.push_back(m);}
    int nl;cfg>>nl;for(int i=0;i<nl;i++){Light l;cfg>>l.p.x>>l.p.y>>l.p.z>>l.power.x>>l.power.y>>l.power.z>>l.radius;lights.push_back(l);}
    int w,h,ss;V origin,look;float span;cfg>>w>>h>>ss>>origin.x>>origin.y>>origin.z>>look.x>>look.y>>look.z>>span>>intensity;
    V f=unit(look-origin),r=unit(cross(f,{0,0,1})),up=cross(r,f);float dist=sqrtf(dot(look-origin,look-origin));
    array<float,19> data;
    while(bin.read(reinterpret_cast<char*>(data.data()),sizeof(data))){
        auto v=[&](int i)->V{return {data[i],data[i+1],data[i+2]};};
        V a=v(0),b=v(3),c=v(6);
        tris.push_back({a,b-a,c-a,v(9),v(12),v(15),(a+b+c)/3,int(data[18])});
    }
    ids.resize(tris.size());iota(ids.begin(),ids.end(),0);nodes.reserve(tris.size()/2);build(0,ids.size());
    ofstream rgb(argv[3],ios::binary),depth(argv[4],ios::binary);
    vector<float> pixels(w*h*3),depths(w*h);
    #pragma omp parallel for schedule(dynamic,4)
    for(int y=0;y<h;y++)for(int x=0;x<w;x++){
        V result{};float z=0;
        unsigned rng=hash32(1234+x+y*w);
        for(int s=0;s<ss;s++){
            float jx=ss==1?.5f:(float(s)+rnd(rng))/ss;
            float jy=ss==1?.5f:fmodf((s+.5f)*.618034f+.23f*rnd(rng),1.f);
            V d=unit(f*dist+r*((x+jx-w*.5f)/w*span)+up*((h*.5f-y-jy)/w*span));
            Ray ray(origin,d);Hit hit{400.f};V sample=sky(d);
            if(trace(ray,hit))sample=shade(ray,hit,rng,0);
            result=result+sample;z+=hit.t*dot(d,f);
        }
        int i=y*w+x;result=result/ss;pixels[3*i]=result.x;pixels[3*i+1]=result.y;pixels[3*i+2]=result.z;depths[i]=z/ss;
    }
    rgb.write(reinterpret_cast<char*>(pixels.data()),pixels.size()*4);depth.write(reinterpret_cast<char*>(depths.data()),depths.size()*4);
}
