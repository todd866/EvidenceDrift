"""One-sided compliant contact with the CT-derived elastic strip."""
import numpy as np
from browwave import data,variants,assemble,histories


def responses(slab):
    for cut,h,sites in [(1500,.2,[26,38,51]),(1500,.1,[26,38,51]),
                        (1300,.2,[38]),(1700,.2,[38]),(1500,.05,[38])]:
        systems = [assemble(m) for m in variants(slab>cut)]
        common = systems[0][4]==systems[1][4]
        for site in sites:
            yield cut,h,site,[histories(s,common,site,h,1,200)[1] for s in systems]


def contact(g,h,m,k):
    # Object and strip start just touching. Incoming energy is 1/2.
    n = len(g)
    x = np.zeros(n)
    force = np.zeros(n)
    v = 1/np.sqrt(m)
    kernel = np.ascontiguousarray(g[:,0])
    assert kernel[0]==0
    for i in range(1,n):
        x[i] = x[i-1]+h*v
        y = h*(kernel[1:i+1]@force[i-1::-1])
        force[i] = k*max(0.,x[i]-y)
        v -= h*force[i]/m
    u = np.column_stack([h*np.convolve(force,z)[:n] for z in g.T])
    np.testing.assert_allclose(force,k*np.maximum(0,x-u[:,0]),atol=1e-10)
    return x,force,u


def metrics(g,h,m,k):
    x,f,u = contact(g,h,m,k)
    # From the object and strip equations, each centred work increment is
    # F_i times the corresponding centred displacement increment.
    work = np.cumsum(f[1:-1]*(u[2:,0]-u[:-2,0])*.5)
    kinetic = .5*m*(np.diff(x)[1:]/h)**2
    spring = .5*f[2:]*f[1:-1]/k
    drift = max(abs(2*(work+kinetic+spring)-1))
    episodes = np.sum((f[1:]>0)&(f[:-1]==0))
    return np.r_[np.max(abs(u),axis=0),max(f),h*sum(f[:-1])],episodes,int(f[-1]>0),drift,f


def sweep(items):
    print("cut step site mass spring packed/original front rear shared force impulse "
          "episodes_A B active_at_end_A B max_energy_error replay_front rear shared")
    for cut,h,site,gs in items:
        for m in (2,10,50,250,500):
            for k in (.1,.5,2,8):
                (a,i,u,e,f),(b,j,v,d,_) = [metrics(g,h,m,k) for g in gs]
                # Give the packed strip precisely the original contact history.
                replay = np.array([max(abs(h*np.convolve(f,z)[:len(f)]))
                                   for z in gs[1].T])/a[:3]
                print(cut,h,site,m,k,*(f"{r:.6f}" for r in b/a),i,j,u,v,
                      f"{max(e,d):.7f}",*(f"{r:.6f}" for r in replay),flush=True)


if __name__ == "__main__":
    sweep(responses(data()))
