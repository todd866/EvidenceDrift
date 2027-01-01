"""Recoil and internal response of an isolated CT-derived strip."""
from pathlib import Path
import numpy as np
from browpairs import SPACING
from browwave import data,variants,assemble,impulse
from browbounce import metrics


def rigid(points,mass):
    r = points-np.average(points,axis=0,weights=mass)
    basis = np.stack([np.broadcast_to(e,r.shape) for e in np.eye(3)] +
                     [np.cross(e,r) for e in np.eye(3)],axis=2).reshape(-1,6)
    weighted = basis.T*np.repeat(mass,3)
    return basis,np.linalg.solve(weighted@basis,weighted)


def response(system,common,site,h):
    nodes,K,mass,front,rear = system
    x,y,z = nodes.T
    patch = (abs(x-site)<=4)&(abs(z-4)<=2)
    same = (x>1)&(x<76)&(y==rear[x,z])&common[x,z]
    obs = np.zeros((3,3*len(nodes)))
    for row,sel in zip(obs,[patch&(y==front[x,z]),patch&(y==rear[x,z]),same]):
        row[1::3] = sel/sel.sum()
    assert np.count_nonzero(obs[0])==np.count_nonzero(obs[1])==45
    basis,project = rigid(nodes*SPACING,mass)
    np.testing.assert_allclose(K@basis,0,atol=1e-10)
    speed = project@(obs[0]/np.repeat(mass,3))
    n = round(200/h)
    trace = impulse(K,np.repeat(mass,3),obs[0],np.vstack([obs,project]),h,n)
    np.testing.assert_allclose(trace[:,3:],np.arange(n+1)[:,None]*h*speed,atol=1e-10)
    drift = trace[:,3:]@(obs@basis).T
    return np.column_stack((trace[:,:3],trace[:,:3]-drift)),float(obs[0]@basis@speed)


def runs():
    slab = data()
    for cut,h,sites in [(1500,.1,[26,38,51]),(1500,.2,[26,38,51]),
                        (1300,.2,[38]),(1700,.2,[38]),(1500,.05,[51])]:
        systems = [assemble(m) for m in variants(slab>cut)]
        common = systems[0][4]==systems[1][4]
        for site in sites:
            yield cut,h,site,[response(s,common,site,h) for s in systems]


def outcome(g,coefficient,h,m,k):
    peaks,episodes,end,error,_ = metrics(g,h,m,k)
    impulse_total = peaks[-1]
    rigid_energy = impulse_total**2*coefficient
    internal = 1-(1-impulse_total/np.sqrt(m))**2-rigid_energy
    assert internal>=-error and not end
    return peaks,error,rigid_energy,internal


def sweep(items):
    print('cut step site mass spring clampRear freeFront freeRear freeShared residualFront residualRear residualShared force impulse rigidA rigidB internalA internalB error')
    ref = np.loadtxt(Path(__file__).with_name('browbounce.txt'),skiprows=1)
    for cut,h,site,systems in items:
        for m in (2,10,50,250):
            for k in (.1,.5,2,8):
                select = ref[(ref[:,:5]==[cut,h,site,m,k]).all(axis=1)]
                clamp = select[0,6] if len(select) else np.nan
                (a,e,r,u),(b,f,s,v) = [outcome(g,c,h,m,k) for g,c in systems]
                print(cut,h,site,m,k,*(f'{x:.6f}' for x in [clamp,*list(b/a),r,s,u,v,max(e,f)]),flush=True)


if __name__=='__main__':
    sweep(runs())
