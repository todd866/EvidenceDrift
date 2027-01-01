"""Different contact histories with identical mean forces at all three patches."""
from itertools import combinations_with_replacement
import numpy as np
from scipy.optimize import linprog
from browframe import crop, loads, factor, load_region, choose, stiffness, CORNERS, SPACING, brick


def response(raw, r, held, reference=None):
    cells = crop(raw, r)
    nodes, index = np.unique((cells[:, None, :] + CORNERS).reshape(-1, 3),
                             axis=0, return_inverse=True)
    elements = index.reshape(-1, 8)
    A, dofs = stiffness(elements, SPACING)
    x, y, z = nodes.T
    fixed = (x == -r) | (x == 77+r)
    if held:
        fixed |= (z == -r) | (z == 8+r)
    active = np.repeat(~fixed, 3)
    F = loads(nodes)
    assert not F[~active].any()
    points = nodes[F[1::3].sum(1)>0]
    f = F[active]
    K = A[active, :][:, active].tocsr()
    inv = factor(K)
    u = inv(f)
    assert abs(K@u-f).max() < 1e-9
    C = f.T@u
    if reference is None:
        assert r == 0 and not held
        U = np.zeros_like(F)
        U[active] = u
        du = U[dofs]
        frac = (du*(brick(SPACING)@du)).sum(1)/C.diagonal()
        np.testing.assert_allclose(frac.sum(0), 1)
        eligible = (cells[:,0]>=8) & (cells[:,0]<69)
        reference = points, [cells[choose(v, eligible, 323)]
                             for v in (frac[:,1],frac.mean(1))]
    np.testing.assert_array_equal(points, reference[0])
    lookup = {tuple(p):i for i,p in enumerate(cells)}
    result = []
    for plan in reference[1]:
        ids = [lookup[tuple(p)] for p in plan]
        extra,_ = stiffness(elements[ids], SPACING)
        extra.resize(A.shape)
        B = extra[active,:][:,active]
        v = u
        for _ in range(16):
            v = u - .2*inv(B@v)
            if abs(K@v+.2*(B@v)-f).max()<1e-10:
                break
        assert abs(K@v+.2*(B@v)-f).max()<1e-9
        result.append(f.T@v)
    for M in [C,*result]:
        np.testing.assert_allclose(M,M.T,atol=1e-9)
        assert np.linalg.eigvalsh(M).min()>0
    D = 100*(result[1]-result[0])
    return (C+C.T)/2, (D+D.T)/2, reference


def score(C,D,p):
    return ((p@D)*p).sum(axis=-1)/((p@C)*p).sum(axis=-1)


def grid(n):
    xy = [(i,j) for i in range(n+1) for j in range(n+1-i)]
    ids = {p:k for k,p in enumerate(xy)}
    triangles = []
    for i,j in xy:
        if i+j<n:
            a,b = ids[i+1,j],ids[i,j+1]
            triangles.append([ids[i,j],a,b])
            if i+j<n-1:
                triangles.append([ids[i+1,j+1],a,b])
    return np.array([[i,j,n-i-j] for i,j in xy])/n, np.array(triangles)


def slack(C,D,plane,t):
    # Bound (D[p,p] - plane[p] C[p,p]) / C[p,p] over all triangles.
    c,d,l = t@C@t.transpose(0,2,1),t@D@t.transpose(0,2,1),t@plane
    lower = 0.
    for i,j,k in combinations_with_replacement(range(3),3):
        den = c[:,i,j]+c[:,j,k]+c[:,k,i]
        assert den.min()>0
        num = (d[:,i,j]+d[:,j,k]+d[:,k,i] - l[:,k]*c[:,i,j]
               - l[:,i]*c[:,j,k] - l[:,j]*c[:,k,i])
        lower = min(lower, (num/den).min())
    return -lower


def bounds(C,D,p,mesh):
    P,tri = mesh
    y = score(C,D,P)
    out = []
    for sign in [1,-1]:
        sol = linprog(sign*y, A_eq=P.T,b_eq=p,options={'dual_feasibility_tolerance':1e-9})
        assert sol.success
        np.testing.assert_allclose(sol.x@P,p,atol=1e-9)
        plane = sol.eqlin.marginals
        gap = slack(C,sign*D,plane,P[tri]) + sol.fun-plane@p
        out.extend([sign*sol.fun,gap])
    return out


def report(raw):
    mesh = grid(100)
    base = None
    print('extra held centre% | separate simultaneous min gap max gap (points) | separate simultaneous (0.001 units)')
    for r in [0,2,4,8]:
        for held in [False,True]:
            C,D,base = response(raw,r,held,base)
            for m in [.4,.5,.6,.7]:
                p = np.array([(1-m)/2,m,(1-m)/2])
                v = [p@score(C,D,np.eye(3)),score(C,D,p),*bounds(C,D,p,mesh)]
                v.extend([10*p@D.diagonal(),10*p@D@p])
                print(r,int(held),round(100*m),*(f'{x:.5f}' for x in v),flush=True)


if __name__ == '__main__':
    report(load_region())
