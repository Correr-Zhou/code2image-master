/* Two-buffer explicit Euler integration. Neumann boundary condition on all four edges.
   The five-point Laplacian uses unit grid spacing; no clamping or random time evolution. */
#include <string.h>
#include <stddef.h>
void evolve(float *u, float *v, float *un, float *vn, const float *feed,
            const float *kill, int nx, int ny, int steps, float du, float dv, float dt) {
    float *first_u = u, *first_v = v;
    for (int t = 0; t < steps; t++) {
        for (int y = 0; y < ny; y++) {
            int j = y*nx, north = (y > 0 ? y-1 : y)*nx, south = (y+1 < ny ? y+1 : y)*nx;
            for (int x = 0; x < nx; x++) {
                int i=j+x, l=i-(x>0), r=i+(x+1<nx);
                float a=u[i], b=v[i], reaction = a*b*b;
                float lapu = u[l]+u[r]+u[north+x]+u[south+x]-4*a;
                float lapv = v[l]+v[r]+v[north+x]+v[south+x]-4*b;
                un[i] = a + dt*(du*lapu-reaction+feed[i]*(1-a));
                vn[i] = b + dt*(dv*lapv+reaction-(feed[i]+kill[i])*b);
            }
        }
        float *p = u; u=un; un=p;
        p=v; v=vn; vn=p;
    }
    if (first_u != u) {
        memcpy(first_u,u,(size_t)nx*ny*sizeof(float));
        memcpy(first_v,v,(size_t)nx*ny*sizeof(float));
    }
}
