// Twice the log likelihood gain on excess lengths, relative to one rate.
// Positive data only. Report best of three starts plus the one-rate solution.
#include <cmath>
#include <algorithm>
extern "C" void mixture(int n, const double* x, double* out) {
    double sum=0;
    for(int i=0;i<n;++i) sum+=x[i];
    const double r=n/sum, base=n*(std::log(r)-1);
    out[0]=0; out[1]=out[2]=r; out[3]=1; out[4]=0;
    const double starts[][3]={{15,180,.03},{55,180,.35},{100,5000,.98}};
    for(auto &s:starts) {
        double a=s[0], b=s[1], p=s[2], last=-INFINITY;
        for(int iter=0;iter<=1000;++iter) {
            double ca=std::log(p*a), cb=std::log((1-p)*b);
            double u=0,v=0,w=0,z=0,ll=0;
            for(int i=0;i<n;++i) {
                double A=ca-a*x[i], B=cb-b*x[i];
                double t=std::exp(-std::abs(A-B));
                double left=(A>=B ? 1:t)/(1+t), right=(A>=B?t:1)/(1+t);
                ll+=std::max(A,B)+std::log1p(t);
                u+=left; v+=right; w+=left*x[i]; z+=right*x[i];
            }
            if(2*(ll-base)>out[0]) {
                out[0]=2*(ll-base);out[1]=a;out[2]=b;out[3]=p;out[4]=iter;
            }
            if(std::abs(ll-last)<1e-8 || w==0 || z==0) break;
            last=ll;
            p=u/(u+v);
            if(p<=0 || p>=1) break;
            a=u/w; b=v/z;
        }
    }
}
