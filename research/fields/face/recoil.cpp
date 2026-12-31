// Dimensionless unilateral springs, velocity Verlet, axial translation and pitch.
// g contains sorted initial clearances, arm the corresponding signed lever / R.
#include <algorithm>
#include <cmath>

extern "C" int pulse(int n, const double* g, const double* arm, double area,
                     double eye_arm, double inv_mass, double inv_inertia,
                     double speed, double dt, double* out) {
    double radius = std::abs(eye_arm);
    for (int i=0; i<n; ++i) {
        if (i && g[i]<g[i-1]) return -1;
        radius = std::max(radius, std::abs(arm[i]));
    }
    const double inv_mu = 1+inv_mass;
    // All relative closing speeds are nonincreasing. No second episode follows exit.
    if (inv_mu <= inv_inertia*radius*radius) return -2;
    double x = n ? std::min(g[0],0.) : 0.;
    double s=0, v=speed, w=0;
    std::fill(out,out+6,0.);
    for (int k=0; k<100000; ++k) {
        const double eye=std::max(0.,x-eye_arm*s);
        double f=eye, torque=eye*eye_arm, store=eye*eye;
        const double limit=x+radius*std::abs(s);
        for (int i=0; i<n && g[i]<=limit; ++i) {
            double dent=x-g[i]-arm[i]*s;
            if (dent>0) {
                f+=area*dent;
                torque+=area*dent*arm[i];
                store+=area*dent*dent;
            }
        }
        const double ax=-inv_mu*f, as=inv_inertia*torque;
        if (k) {
            v+=ax*dt/2;
            w+=as*dt/2;
        }
        const double energy=v*v/inv_mu+(inv_inertia ? w*w/inv_inertia : 0.)+store;
        out[0]=std::max(out[0],eye);
        out[1]=std::max(out[1],f);
        out[2]=std::max(out[2],std::abs(w));
        out[3]=std::max(out[3],std::abs(energy*inv_mu/(speed*speed)-1));
        out[4]=std::max(out[4],std::abs(s));
        out[5]=(speed-v)/inv_mu;
        if (!f && v+radius*std::abs(w)<0) return k;
        v+=ax*dt/2;
        w+=as*dt/2;
        x+=v*dt;
        s+=w*dt;
    }
    return -3;
}
