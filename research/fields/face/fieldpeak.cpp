#include <algorithm>
#include <cmath>
#include <cstdint>

// Extremal eigenvalues of a symmetric 3x3 tensor via its traceless part.
extern "C" void sample(int n, const int32_t *elem, const double *slopes,
                       const double *u, double *peak, double weight) {
    #pragma omp parallel for schedule(static)
    for (int i=0; i<n; ++i) {
        double g[3][3]={};
        for (int j=0;j<8;++j) {
            const double *v=u+3*elem[8*i+j];
            for (int k=0;k<3;++k) {
                g[k][0] += (j&4 ? .25 : -.25)*v[k];
                g[k][1] += (j&2 ? .25 : -.25)*v[k];
                g[k][2] += (j&1 ? .125 : -.125)*v[k];
            }
        }
        for (int k=0;k<3;++k) {
            g[k][0] -= slopes[2*i]*g[k][1];
            g[k][2] -= slopes[2*i+1]*g[k][1];
        }
        double a=g[0][0], b=g[1][1], c=g[2][2];
        double d=(g[0][1]+g[1][0])*.5, e=(g[1][2]+g[2][1])*.5, f=(g[2][0]+g[0][2])*.5;
        double tr=a+b+c, mu=1.0/2.6, lambda=.3/(1.3*.4);
        double off=2*(d*d+e*e+f*f);
        double w=mu*(a*a+b*b+c*c+off)+.5*lambda*tr*tr;
        double *p=peak+3*i;
        p[2]+=weight*w;
        a-=tr/3; b-=tr/3; c-=tr/3;
        double s=std::sqrt((a*a+b*b+c*c+off)/6);
        if (tr/3+2*s <= p[0] && -tr/3+2*s <= p[1]) continue;
        double theta=0;
        if (s>0) {
            double r=(a*b*c+2*d*e*f-a*e*e-b*f*f-c*d*d)/(2*s*s*s);
            theta=std::acos(std::clamp(r,-1.,1.))/3;
        }
        p[0]=std::max(p[0],tr/3+2*s*std::cos(theta));
        p[1]=std::max(p[1],-tr/3+2*s*std::cos(theta-1.047197551196597746));
    }
}
