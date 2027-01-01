"""Volume preserving shear of a CT strip and contact through a bank of springs."""
import numpy as np
from scipy import sparse
from browstrain import principal
from browpairs import CORNERS,SPACING,variants,data
from voxel import material,strain


def operator(at,slope):
    b = strain(at,SPACING)
    gradients = np.stack([b[i,i::3] for i in range(3)])
    gradients[0] -= slope*gradients[1]
    out = np.zeros_like(b)
    for i,j in enumerate([1,2,0]):
        out[i,i::3] = gradients[i]
        out[i+3,i::3] = gradients[j]
        out[i+3,j::3] = gradients[i]
    return out


def brick(slope):
    out = np.zeros((24,24))
    for at in (2*CORNERS-1)/np.sqrt(3):
        b = operator(at,slope)
        out += b.T@material()@b*np.prod(SPACING)/8
    return out


def build(mask,amount):
    cells = np.argwhere(mask)
    nodes,inverse = np.unique((cells[:,None,:]+CORNERS).reshape(-1,3),axis=0,return_inverse=True)
    elements = inverse.reshape(-1,8)
    x,y,z = nodes.T
    shift = -amount*np.exp(-.5*((np.arange(mask.shape[0]+1)-38)/8)**2)
    slopes = np.diff(shift)/SPACING[0]
    points = nodes*SPACING
    points[:,1] += shift[x]
    mass = np.bincount(elements.ravel())*np.prod(SPACING)/8
    dofs = (3*elements[:,:,None]+np.arange(3)).reshape(-1,24)
    matrices = np.stack([brick(s) for s in slopes])
    K = sparse.coo_matrix((matrices[cells[:,0]].ravel(),
                           (np.repeat(dofs,24,axis=1).ravel(),np.tile(dofs,(1,24)).ravel())),
                          shape=(3*len(nodes),)*2).tocsr()
    for e in np.eye(3):
        np.testing.assert_allclose(K@np.cross(e,points).ravel(),0,atol=1e-10)
    front = np.full((mask.shape[0]+1,mask.shape[2]+1),mask.shape[1]+1)
    np.minimum.at(front,(x,z),y)
    return nodes,points,mass,K,elements,slopes,y==front[x,z]


def run(mask,system,site,mode,h,m=250.,k=8.,normal=(0.,1.,0.),return_peaks=False,trace=None,extra_ids=(),anchors=None,duration=200):
    normal = np.asarray(normal, dtype=float)
    if normal.shape != (3,) or not np.isclose(normal@normal,1.,rtol=0,atol=1e-12):
        raise ValueError("contact normal must be a unit vector")
    nodes,points,mass,K,elements,slopes,front = system
    reaction = np.zeros(3)
    if anchors is not None:
        anchors = np.asarray(anchors, dtype=float)
        if anchors.shape != mass.shape or not np.isfinite(anchors).all() or (anchors < 0).any():
            raise ValueError("one finite nonnegative spring stiffness per node required")
        K = K + sparse.diags(np.repeat(anchors,3))
    x,y,z = nodes.T
    face = front&(abs(x-site)<=4)&(abs(z-4)<=2)
    assert face.sum()==45
    face = np.flatnonzero(face)
    depth = points[face]@normal
    gaps = depth-depth.min() if mode=='flat' else np.zeros_like(depth)
    x,y,z = np.where(mask)
    patch = (abs(x+.5-site)<=4)&(abs(z+.5-4)<=2)
    ids = np.r_[np.where(patch&(y==mask.argmax(1)[x,z]))[0],
                np.where(patch&(y==mask.shape[1]-1-mask[:,::-1,:].argmax(1)[x,z]))[0]]
    assert len(ids)==64
    if len(extra_ids):
        if not return_peaks or trace is None:
            raise ValueError("extra elements require a trace and peak output")
        ids = np.concatenate((ids,np.asarray(extra_ids,dtype=int)))
    B = np.array([operator(np.zeros(3),slopes[i]) for i in x[ids]])
    active = elements[ids]
    old = np.zeros_like(points)
    u = old.copy()
    pos,prev = 0.,-h/np.sqrt(m)
    peak = np.zeros((len(ids),2))
    peakforce = 0.
    count = 0
    assert h*h*(max(np.asarray(abs(K).sum(axis=1)).ravel()/np.repeat(mass,3))+
                2*k/min(m,mass.min()*45))<4
    for i in range(round(duration/h)+1):
        loads = (k/45)*np.maximum(0.,pos-gaps-u[face]@normal)
        force = loads.sum()
        count = max(count,int((loads>0).sum()))
        peakforce = max(peakforce,force)
        e = np.einsum('ijk,ik->ij',B,u[active].reshape(-1,24))
        reading = principal(e)
        if trace is not None:
            trace[i] = reading[32:,0]
        peak = np.maximum(peak,reading)
        if i==round(duration/h):
            break
        prev,pos = pos,2*pos-prev-h*h*force/m
        rhs = -(K@u.ravel()).reshape(-1,3)
        if anchors is not None:
            reaction += h*(anchors@u)
        rhs[face] += loads[:,None]*normal
        old,u = u,2*u-old+h*h*rhs/mass[:,None]
    v = (u-old)/h
    speed = (pos-prev)/h
    p = (mass[:,None]*v).sum(0)
    p += reaction  # restore impulse transmitted to the supports
    np.testing.assert_allclose(p,normal*(np.sqrt(m)-m*speed),atol=1e-8)
    spring = np.sum(loads*np.maximum(0.,prev-gaps-old[face]@normal))
    energy = m*speed**2+np.sum(mass[:,None]*v**2)+old.ravel()@(K@u.ravel())+spring
    if return_peaks:
        return ids,peak
    return [count,peakforce,p@normal,force,abs(energy-1),
            *np.quantile(peak.reshape(2,32,2),.95,axis=1).ravel(),
            *peak.reshape(2,32,2).max(1).ravel()]


def main():
    mask = variants(data()>1500)[0]
    print('shift site contact step maxNodes peakForce impulse lastForce energyGap frontT frontC rearT rearC maxFT maxFC maxRT maxRC')
    for amount in (0,3,-3):
        system = build(mask,amount)
        for site in (38,26,51):
            for mode in ('flat','fitted'):
                for h in ([.1,.05] if site==38 else [.1]):
                    n,*vals = run(mask,system,site,mode,h)
                    print(amount,site,mode,h,n,*(f'{r:.8f}' for r in vals),flush=True)


if __name__=='__main__':
    main()
