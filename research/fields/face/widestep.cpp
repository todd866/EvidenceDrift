// Each row indexes a local 3 by 3 block stencil. Nodes with identical
// arrangements of incident bricks share the same stiffness coefficients.
#include <cstdint>
extern "C" void advance(int n, const int32_t *id, const int32_t *links,
                        const double *blocks, const double *scale,
                        const double *u, double *prev) {
    #pragma omp parallel for schedule(static)
    for (int i=0;i<n;++i) {
        const double *k = blocks + id[i]*243;
        const int32_t *to = links + i*27;
        double a=0, b=0, c=0;
        for(int j=0;j<27;++j,k+=9) {
            const double *x = u + 3*to[j];
            a += k[0]*x[0]+k[1]*x[1]+k[2]*x[2];
            b += k[3]*x[0]+k[4]*x[1]+k[5]*x[2];
            c += k[6]*x[0]+k[7]*x[1]+k[8]*x[2];
        }
        prev[3*i] = 2*u[3*i]-prev[3*i]-scale[i]*a;
        prev[3*i+1] = 2*u[3*i+1]-prev[3*i+1]-scale[i]*b;
        prev[3*i+2] = 2*u[3*i+2]-prev[3*i+2]-scale[i]*c;
    }
}
