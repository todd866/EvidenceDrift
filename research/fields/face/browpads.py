"""Static contact with 135 unilateral normal springs at three brow patches."""
import numpy as np
from browframe import crop, loads, factor, load_region, stiffness, CORNERS, SPACING
from browspread import response


def matrices(raw, r, held, ref):
    cells = crop(raw, r)
    nodes, index = np.unique((cells[:,None,:]+CORNERS).reshape(-1,3),
                             axis=0, return_inverse=True)
    elements = index.reshape(-1,8)
    A,_ = stiffness(elements, SPACING)
    x,_,z = nodes.T
    fixed = (x == -r) | (x == 77+r)
    if held:
        fixed |= (z == -r) | (z == 8+r)
    active = np.repeat(~fixed,3)
    F = loads(nodes)
    np.testing.assert_array_equal(nodes[F[1::3].sum(1)>0],ref[0])
    rows = np.flatnonzero(F[active].sum(1)>0)
    W = F[active][rows]
    assert len(rows)==135
    lookup = {tuple(p):i for i,p in enumerate(cells)}
    result = []
    for plan in [None,*ref[1]]:
        K = A
        if plan is not None:
            extra,_ = stiffness(elements[[lookup[tuple(p)] for p in plan]], SPACING)
            extra.resize(A.shape)
            K = A+.2*extra
        K = K[active,:][:,active].tocsr()
        inv = factor(K)
        H = np.zeros((135,135))
        for start in range(0,135,15):
            b = np.zeros((K.shape[0],15))
            b[rows[start:start+15],np.arange(15)] = 1
            u = inv(b)
            assert abs(K@u-b).max()<1e-8
            H[:,start:start+15] = u[rows]
        assert abs(H-H.T).max()<1e-8
        H = (H+H.T)/2
        assert np.linalg.eigvalsh(H).min()>0
        if result:
            assert np.linalg.eigvalsh(result[0]-H).min()>-1e-8
        result.append(H)
    return np.array(result), W


def solve(H,g,groups=None,totals=None):
    # Active set. Start feasible, move to the affine minimum on each face.
    q = np.zeros(len(g))
    if groups is None:
        groups = np.ones((len(g),1))
        totals = np.ones(1)
    for group,total in zip(groups.T,totals):
        ids = np.flatnonzero(group)
        q[ids[g[ids].argmin()]] = total
    face = q>0
    for _ in range(1000):
        i = np.flatnonzero(face)
        G = groups[i].astype(float)
        ab = np.linalg.solve(H[np.ix_(i,i)],np.c_[G,g[i]])
        a,b = ab[:,:-1],ab[:,-1]
        travel = np.linalg.solve(G.T@a,totals+G.T@b)
        v = a@travel-b
        neg = v < -1e-11
        if neg.any():
            j = i[neg]
            ratios = q[j]/(q[j]-v[neg])
            q[i] += ratios.min()*(v-q[i])
            face[j[ratios.argmin()]] = False
            q[~face] = 0
            continue
        q[i] = v
        gap = H@q+g-groups@travel
        if gap.min()>=-1e-10:
            assert abs(q.sum()-1)<1e-9 and q.min()>-1e-9 and abs(q*gap).max()<1e-9
            assert abs(q@groups-totals).max()<1e-9
            return q, travel, (travel@totals+g@q)/2
        face[gap.argmin()] = True
    raise RuntimeError('active set failed')


def trial(M,W,g,pad):
    groups = W>0
    def run(mask):
        local = g[mask]-g[mask].min()
        H = M[:,mask][:,:,mask]+np.eye(sum(mask))*pad
        ans = [solve(h,local) for h in H]
        q = np.array([a[0] for a in ans])
        values = np.array([[a[1][0],a[2]] for a in ans])
        assert (values[0,1]>=values[1:,1]-1e-9).all()
        return q, 100*(values[2]-values[1])/values[0]
    q, together = run(np.ones(len(g),bool))
    shares = q@groups
    separate = shares[0]@np.array([run(mask)[1] for mask in groups.T])
    return shares, (q[0]>1e-8).sum(), np.r_[separate,together]


def report(raw):
    ref = response(raw,0,False)[2]
    depth = ref[0][:,1]
    shape = (depth-depth.min())/np.ptp(depth)
    print('r held pad gap | baseline shares (%) | nodes | separate travel, mean | together travel, mean (points) | max shift (points)')
    for r,held in [(0,False),(0,True),(8,False),(8,True)]:
        M,W = matrices(raw,r,held,ref)
        C = W.T@M[0]@W
        D = 100*W.T@(M[2]-M[1])@W
        print('prior separate at 50%',r,int(held),f'{np.array([.25,.5,.25])@(D.diagonal()/C.diagonal()):.5f}')
        for pad in [0,5,50]:
            for gap in [0,1,4,16]:
                g = shape*gap
                shares,count,delta = trial(M,W,g,pad)
                def display(label,shares,count,delta):
                    print(label,r,int(held),pad,gap,*(f'{x:.2f}' for x in 100*shares[0]),count,
                          *(f'{x:.5f}' for x in delta),f'{100*abs(shares[1:]-shares[0]).max():.3f}',flush=True)
                display('raw',shares,count,delta)
                target = np.array([.25,.5,.25])
                groups = W>0
                q,t,_ = solve(M[0]+pad*np.eye(len(g)),g,groups,target)
                adjusted = g-groups@t
                adjusted -= adjusted.min()
                qc,_,_ = solve(M[0]+pad*np.eye(len(g)),adjusted)
                np.testing.assert_allclose(q,qc,atol=1e-9)
                shares,count,delta = trial(M,W,adjusted,pad)
                np.testing.assert_allclose(shares[0],target,atol=1e-9)
                display('matched',shares,count,delta)


if __name__ == '__main__':
    report(load_region())
