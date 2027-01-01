"""Marriage before training. Last axes are wife's origin, husband's origin."""
import numpy as np


def pairs(q,m,a,b):
    # Origin 0 denotes a diving mother. a,b are the two family channels.
    q,m,a,b = np.broadcast_arrays(q,m,a,b)
    if np.any((q<=0)|(q>=1)|(m<0)|(m>1)|(a<0)|(b<0)|(a+b>1)):
        raise ValueError("invalid probability")
    share = np.stack([q,1-q],axis=-1)
    joint = share[..., :,None]*((1-m[...,None,None])*np.eye(2)
                               +m[...,None,None]*share[...,None,:])
    train = (a[...,None,None]*np.array([[1,1],[0,0]])
             +b[...,None,None]*np.array([[1,0],[1,0]])
             +((1-a-b)*q)[...,None,None])
    return np.stack([joint*train,joint*(1-train)],axis=-3)


def step(g,w,s):
    # g[..., natal role, copies], w[..., adult role, wife origin, husband origin]
    x = g[...,1]*.5+g[...,2]
    # Expected maternal gamete bearing the allele times reproductive weight
    gain = g[...,1]*.5+2*g[...,2]
    strength = np.stack([s,np.zeros_like(s)],axis=-1)[...,None]
    mass = 1+2*strength*x[...,None,:]
    positive = x[...,None,:]+strength*gain[...,None,:]
    den = (w*mass[...,None]).sum(axis=(-1,-2))
    two = (w*positive[...,None]*x[...,None,None,:]).sum(axis=(-1,-2))/den
    zero = (w*(mass-positive)[...,None]*(1-x[...,None,None,:])).sum(axis=(-1,-2))/den
    return np.stack([zero,1-zero-two,two],axis=-1)


def run(q,m,a,b,s=.05,p=.02,n=616):
    w = pairs(q,m,a,b)
    g = np.array([[(1-p)**2,2*p*(1-p),p*p]]*2)
    for _ in range(n):
        g = step(g,w,s)
    x,y = np.moveaxis(g[...,1]*.5+g[...,2],-1,0)
    return x,y,q*x+(1-q)*y


def report():
    print("m own in_law P(own diver|diver) P(in_law diver|diver) child_D child_O total")
    q = .1
    for m in (0,.01,.04,.05,.25,.5,.75,1):
        for a,b in [(1.,0.),(.5,.5),(0.,1.),(1-m,0.),(0.,0.)]:
            d = pairs(q,m,a,b)[0]/q
            print(m,a,b,*(f"{v:.9f}" for v in
                          (d[0].sum(),d[:,0].sum(),*run(q,m,a,b))))
    print("m n in_law_total own_community_total")
    for m in (.01,.04):
        for n in (200,616,3700):
            print(m,n,*(f"{run(q,m,a,b,n=n)[2]:.9f}" for a,b in [(0,1),(1-m,0)]))
    print("n q s m_at_largest_absolute_gap in_law_total own_community_total min_delta max_delta")
    print("Matched own-mother association. Delta = in-law minus own/community.")
    m,q,s = [z.ravel() for z in np.meshgrid(np.arange(101)/100,
                                            [.02,.1,.25],[.005,.02,.05,.1])]
    for n in (50,200,616,3700):
        A = run(q,m,0,1,s,n=n)[2]
        B = run(q,m,1-m,0,s,n=n)[2]
        for share in np.unique(q):
            for effect in np.unique(s):
                idx = np.flatnonzero((q==share)&(s==effect))
                delta = A[idx]-B[idx]
                k = idx[np.argmax(abs(delta))]
                print(n,share,effect,f"{m[k]:.2f} {A[k]:.9f} {B[k]:.9f}",
                      f"{delta.min():.9f} {delta.max():.9f}")


if __name__ == "__main__":
    report()
