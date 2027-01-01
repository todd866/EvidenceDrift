"""Transient unit-impulse responses of the UNC frontal strip."""
import numpy as np
from browpairs import CORNERS, SPACING, data, stiffness, variants


def assemble(mask):
    nodes, index = np.unique((np.argwhere(mask)[:,None,:]+CORNERS).reshape(-1,3),
                             axis=0,return_inverse=True)
    elements = index.reshape(-1,8)
    K,_ = stiffness(elements,SPACING)
    mass = np.bincount(elements.ravel())*np.prod(SPACING)/8
    assert mass.sum()==mask.sum()*np.prod(SPACING)
    x,y,z = nodes.T
    front = np.full((78,9),56)
    rear = np.zeros_like(front)
    np.minimum.at(front,(x,z),y)
    np.maximum.at(rear,(x,z),y)
    return nodes,K,mass,front,rear


def impulse(K,mass,load,readout,h,steps):
    # Half-step velocity starts after a single kick. No external load follows.
    bound = np.max(np.asarray(abs(K).sum(axis=1)).ravel()/mass)
    assert h*h*bound<4
    v = load/mass
    u = np.zeros_like(v)
    initial = v@load
    values = np.empty((steps+1,len(readout)))
    values[0] = 0
    for i in range(1,steps+1):
        u += h*v
        values[i] = readout@u
        ku = K@u
        if i%50==0 or i==steps:
            energy2 = (mass*v)@v + (u-h*v)@ku
            assert abs(energy2/initial-1)<1e-8
        v -= h*ku/mass
    return values


def histories(system,common,site,h,inset,stop):
    nodes,K,mass,front,rear = system
    x,y,z = nodes.T
    free = (x>inset)&(x<77-inset)
    active = np.repeat(free,3)
    patch = (abs(x-site)<=4)&(abs(z-4)<=2)
    face = patch & (y==front[x,z])
    back = patch & (y==rear[x,z])
    same = free & (y==rear[x,z]) & common[x,z]
    assert face.sum()==back.sum()==45 and free[patch].all() and same.any()
    obs = np.zeros((3,3*len(nodes)))
    for row,sel in zip(obs,[face,back,same]):
        row[1::3] = sel/sel.sum()
    obs = obs[:,active]
    return same.sum(),impulse(K[active,:][:,active],np.repeat(mass,3)[active],
                              obs[0],obs,h,round(stop/h))


def pulse(trace,h,duration):
    steps = round(duration/h)
    w = np.sin(np.pi*np.arange(steps+1)/steps)
    w[0] = w[-1] = 0
    w /= w.sum()
    return np.array([np.convolve(y,w)[:len(y)] for y in trace.T]).T


def peaks(trace,h,duration,stop):
    u = pulse(trace,h,duration)[:round(stop/h)+1]
    return np.r_[abs(u).max(axis=0),abs(np.diff(u,axis=0)/h).max(axis=0)]


def run(slab,cut,h,sites,inset=1):
    systems = [assemble(m) for m in variants(slab>cut)]
    assert np.array_equal(systems[0][3],systems[1][3])
    common = systems[0][4]==systems[1][4]
    for site in sites:
        (n,a),(m,b) = [histories(s,common,site,h,inset,200) for s in systems]
        assert n==m
        for stop in (100,200):
            for t in (2,6,18,54):
                ratio = peaks(b,h,t,stop)/peaks(a,h,t,stop)
                print(cut,h,site,inset,n,stop,t,*(f"{v:.5f}" for v in ratio),flush=True)


def report(slab):
    print("cut step site inset shared stop duration packed/original peak displacement "
          "front rear shared, then peak speed front rear shared")
    run(slab,1500,.2,[26,38,51])
    run(slab,1500,.1,[26,38,51])
    for cut in (1300,1700):
        run(slab,cut,.2,[26,51])
    run(slab,1500,.2,[26,51],3)
    refine(slab)


def refine(slab):
    for cut in (1300,1700):
        run(slab,cut,.2,[38])
    run(slab,1500,.2,[38],3)
    for h in (.05,.025):
        run(slab,1500,h,[38])


if __name__ == "__main__":
    report(data())
