"""Centre strains in the freely moving strip. No failure rule."""
import numpy as np
from pathlib import Path
from browfree import assemble,SPACING,variants,data
from voxel import strain,CORNERS


def principal(e):
    # Engineering shear components xy,yz,zx are twice tensor entries.
    tensor = e[:,[0,3,5,3,1,4,5,4,2]].reshape(-1,3,3).copy()
    tensor[:,0,1:] *= .5
    tensor[:,1:,0] *= .5
    tensor[:,1,2] *= .5
    tensor[:,2,1] *= .5
    eig = np.linalg.eigvalsh(tensor)
    return np.maximum(0,np.column_stack((eig[:,2],-eig[:,0])))


def groups(mask,other,site):
    x,y,z = np.where(mask)
    patch = (abs(x+.5-site)<=4)&(abs(z+.5-4)<=2)
    front = y==mask.argmax(1)[x,z]
    rear = y==mask.shape[1]-1-mask[:,::-1,:].argmax(1)[x,z]
    same = rear&(y==mask.shape[1]-1-other[:,::-1,:].argmax(1)[x,z])
    assert not (patch&same).any()
    assert sum(front&patch)==sum(rear&patch)==32
    return dict(front=front&patch,rear=rear&patch,same=same,
                shared=other[mask],whole=np.ones(len(x),bool))


def direct(mask,site,m,k,h,interval):
    nodes,K,mass,front,_ = assemble(mask)
    x,y,z = nodes.T
    face = (abs(x-site)<=4)&(abs(z-4)<=2)&(y==front[x,z])
    assert face.sum()==45
    lookup = np.full(np.array(mask.shape)+1,-1)
    lookup[tuple(nodes.T)] = np.arange(len(nodes))
    elements = lookup[tuple((np.argwhere(mask)[:,None,:]+CORNERS).transpose(2,0,1))]
    assert elements.min()>=0
    B = strain(np.zeros(3),SPACING)
    old = np.zeros_like(nodes,dtype=float)
    u = old.copy()
    pos,prev = 0.,-h/np.sqrt(m)
    peak = np.zeros((len(elements),2))
    peakforce = 0.
    stride = round(interval/h)
    for i in range(round(200/h)+1):
        force = k*max(0.,pos-u[face,1].mean())
        peakforce = max(peakforce,force)
        if i%stride==0:
            e = u[elements].reshape(-1,24)@B.T
            peak = np.maximum(peak,principal(e))
        prev,pos = pos,2*pos-prev-h*h*force/m
        rhs = -(K@u.ravel()).reshape(-1,3)
        rhs[face,1] += force/face.sum()
        old,u = u,2*u-old+h*h*rhs/mass[:,None]
    return peakforce,peak


def main():
    slab = data()
    ref = np.loadtxt(Path(__file__).with_name('browfree.txt'),skiprows=1)
    print('cut step sample site mass spring region count tension95_A B ratio compression95_A B ratio tensionMaxRatio compressionMaxRatio greaterT greaterC')
    for cut,h,interval,sites,loads in [
            (1500,.1,.5,[26,38,51],[(250,8),(10,2)]),
            (1500,.1,.1,[38],[(250,8)]),
            (1500,.05,.5,[38],[(250,8)]),
            (1300,.2,.4,[38],[(250,8)]),(1700,.2,.4,[38],[(250,8)])]:
        a,b = variants(slab>cut)
        for site in sites:
            ga,gb = groups(a,b,site),groups(b,a,site)
            for m,k in loads:
                f,p = direct(a,site,m,k,h,interval)
                g,q = direct(b,site,m,k,h,interval)
                sel = ref[(ref[:,:5]==[cut,h,site,m,k]).all(axis=1)]
                if len(sel):
                    assert abs(g/f-sel[0,12])<6e-7
                for name in ga:
                    u,v = p[ga[name]],q[gb[name]]
                    assert u.shape==v.shape
                    if name!='whole':
                        x,y = np.argwhere(a)[ga[name]],np.argwhere(b)[gb[name]]
                        if name=='rear':
                            x,y = x[:,::2],y[:,::2]
                            ix,iy = (np.lexsort(w.T[::-1]) for w in (x,y))
                            x,y,u,v = x[ix],y[iy],u[ix],v[iy]
                        assert np.array_equal(x,y)
                    s,t = (np.quantile(z,.95,axis=0) for z in [u,v])
                    values = [*np.column_stack((s,t,t/s)).ravel(),*(v.max(0)/u.max(0))]
                    print(cut,h,interval,site,m,k,name,len(u),*(f'{r:.7f}' for r in values),
                          *(np.sum(v>u,axis=0) if name!='whole' else [-1,-1]),flush=True)


if __name__=='__main__':
    main()
