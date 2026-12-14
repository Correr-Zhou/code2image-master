// Raster oil pastel: a blunt side-stick has a slightly ragged asymmetric heel,
// a curved pressure ridge, grooves and pigment pickup at its tail. Pigment
// coverage depends on the tooth under each separate deposit.
#include <algorithm>
#include <cstdint>
#include <cmath>
static inline float clamp(float v,float lo=0.f,float hi=1.f){return std::max(lo,std::min(hi,v));}
static inline uint32_t mix32(uint32_t x){x^=x>>16;x*=0x21f0aaadu;x^=x>>15;x*=0x735a2d97u;return x^(x>>15);}
struct Dice{uint32_t x;float get(){x+=0x9e3779b9u;return (mix32(x)>>8)*(1.f/16777216.f);}};
extern "C" void pastel(int w,int h,float scale,uint32_t seed,const unsigned char* guide,const unsigned char* mat,const float* angle,const float* tooth,const int* object,unsigned char* out){
    Dice r{seed};
    const int pix=w*h;
    for(int i=0;i<pix*3;i++)out[i]=guide[i];
    // Paint on three scales. Large planes receive longer sticks than the small
    // marks within the cut citrus. Stroke density is normalized by footprint.
    for(int pass=0;pass<5;pass++){
        float u=scale*(pass==0?1.f:pass==1?.49f:pass==2?.22f:pass==3?.105f:.65f);
        int number=(int)(pix*(pass==0?.0041f:pass==1?.012f:pass==2?.026f:pass==3?.031f:.00115f)/(scale*scale));
        for(int i=0;i<number;i++){
            int cx=std::min(w-1,int(r.get()*w)),cy=std::min(h-1,int(r.get()*h));int id=cy*w+cx,m=mat[id];
            float baseL=55.f,baseR=12.f,bend=.08f;
            if(m==1){baseL=33;baseR=10;bend=.28f;} // fruit rind
            if(m==2){baseL=75;baseR=6.5f;bend=.055f;} // wood
            if(m==3){baseL=43;baseR=9;bend=.13f;} // paper
            if(m==4){baseL=18;baseR=5;bend=.2f;} // flesh
            if(m==5){baseL=18;baseR=2.9f;bend=.18f;} // leaves, stems, pith and nails
            float ln=std::max(1.5f,u*baseL*(.37f+r.get()*1.14f)),rad=std::max(.68f,u*baseR*(.33f+r.get()*.95f));
            float ar=angle[id]+(r.get()-.5f)*(m==0?.87f:.56f)+(r.get()<.24f?3.14159f:0.f);
            float co=cos(ar),si=sin(ar),curve=ln*bend*(r.get()-.44f),a0=r.get()*6.28f,slant=(r.get()-.5f)*.63f;
            int bw=(int)(std::abs(co)*ln+std::abs(si)*(rad+std::abs(curve))+3), bh=(int)(std::abs(si)*ln+std::abs(co)*(rad+std::abs(curve))+3);
            float value=(r.get()-.46f)*(pass==0?38.f:pass==1?39.f:pass==2?43.f:48.f);
            float warm=(r.get()-.49f)*(m==0?30.f:m==3?18.f:25.f);
            if(pass==4){
                value=(r.get()-.39f)*(m==0?72.f:m==3?34.f:70.f);
                warm=(r.get()-.50f)*(m==0?56.f:m==3?23.f:31.f);
                rad*=.62f;
            }
            float ink[3]={guide[3*id]+value+warm,guide[3*id+1]+value*.91f+.10f*warm,guide[3*id+2]+value*.87f-warm*.78f};
            if(m==1){ink[0]=guide[3*id]+value*.87f;ink[1]+=warm*.52f;ink[2]-=value*.18f;}
            float op=(pass==0?.75f:.68f)*(.53f+.47f*r.get()), dry=r.get(), ridge=r.get(),vary=r.get()*5.5f;
            if(pass==4)op=.76f+.19f*r.get();
            int oid=object[id];
            for(int y=std::max(0,cy-bh);y<=std::min(h-1,cy+bh);y++) for(int x=std::max(0,cx-bw);x<=std::min(w-1,cx+bw);x++){
                int k=y*w+x;float dx=x-cx,dy=y-cy;
                float t=(dx*co+dy*si)/ln;
                if(std::abs(t)>1.13f)continue;
                float q=(-dx*si+dy*co-curve*(t*t-.22f))/rad;
                float env=1.f-.22f*t*t+(.05f+.04f*ridge)*sinf(8*t+a0)+.037f*sinf(21*t+vary);
                float end=1-std::abs(t+q*slant*rad/ln)-.12f*q*q;
                float edge=std::min((env-std::abs(q))*rad,end*ln);
                if(edge<-.7f)continue;
                float toothval=tooth[k], cover=clamp(edge*.52f+.46f+toothval*.55f);
                if(oid!=object[k]){
                    if(mat[k]!=m && (edge>1.65f*scale || pass<2))continue;
                    if(edge>1.2f*scale && pass<2)continue;
                    cover*=.42f;
                }
                float groove=.5f+.5f*sinf(q*rad*1.13f+vary+1.25f*sinf(t*4+a0));
                float alpha=op*cover*clamp(.85f+.47f*toothval-.41f*dry*groove,.07f,1.f);
                float raised=(q<-.42f&&q>-.73f)?3.7f*ridge:0.f;
                float pickup=clamp((t+.35f)*.38f);
                for(int c=0;c<3;c++) {
                    float color=ink[c]*(1-pickup)+guide[k*3+c]*pickup+raised+groove*2.f;
                    out[3*k+c]=(unsigned char)clamp(out[k*3+c]+alpha*(color-out[k*3+c]),0.f,255.f);
                }
            }
        }
    }
}
