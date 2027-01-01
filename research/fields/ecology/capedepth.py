"""Cross-check modelled Klasies distances against published reconstructions."""
from capealign import Path, sys, np, inputs, levels, bridge, coast, distance

from capewalk import terrain, ocean
from itertools import product
from scipy import ndimage as ndi

TARGETS = ((101,1.29),(110,3.20))
DEPTHS = np.arange(.5,60.1,.5)


def curve(z,s,p,depths):
    return np.array([[distance(p*s,l) for l in coast(z,-h,s)] for h in depths])


def accepted(d,r,tol):
    # Require all combinations of two sites and two mesh diagonals to agree.
    return np.max(abs(d-r),axis=(1,2))<=tol+1e-10


def runs(mask):
    idx, = np.where(mask)
    if not len(idx):
        return '-'
    chunks = np.split(idx,np.where(np.diff(idx)>1)[0]+1)
    return ','.join(f'{DEPTHS[a[0]]}-{DEPTHS[a[-1]]}' for a in chunks)


def match(d,stack,tol):
    keep = []
    for age,r in TARGETS:
        low,h,high = stack[age]
        mask = accepted(d,r,tol)&(DEPTHS>=-high)&(DEPTHS<=-low)
        keep.append(DEPTHS[mask]+h)
        yield runs(mask)
    if all(len(a) for a in keep):
        gap = abs(keep[0][:,None]-keep[1]).min()
        yield f'{gap:.2f}'
    else:
        yield '-'


def shifts(z,s,p):
    d = np.linalg.norm((np.indices(z.shape).transpose(1,2,0)-p[0])*s,axis=2)
    at = (z<=-49)&(d<4.2)
    assert at.sum()==6 and (z[at]==-49).all()
    for delta in product((-.25,.25),repeat=6):
        trial = z.copy()
        trial[at] += delta
        side = ocean(trial,-49)
        seed = side.copy()
        seed[:-1] = False
        corner = ndi.binary_propagation(seed,mask=trial<=-49,structure=np.ones((3,3)))
        ds = curve(trial,s,p,[49])
        yield (ds.min(),ds.max(),d[side].min(),d[corner].min(),d[trial<=-49].min())


def main(root):
    z,frac,s,p,_ = inputs(root)
    stack = dict(levels(root))
    for f in (1,2,0):
        zz,ss,pp = terrain(root,f) if f else (z,s,p)
        for h,ds in zip((48.99,49,49.01),curve(zz,ss,pp,[48.99,49,49.01])):
            print('step',15*f or 3,h,round(ds.min(),5),round(ds.max(),5))
    v = np.array(list(shifts(*terrain(root,1))))
    for label,row in zip(('minContour','maxContour','side','corner','any'),v.T):
        print('shift',label,round(row.min(),4),round(row.max(),4),
              'within 3.45, within 4.0',sum(row<=3.45),sum(row<=4.0))
    print('depth power min-max distance km at 101,110 ka and 49m; depth runs m at 101,110 and min offset gap for 0.10 then 0.25 km')
    extra = [-stack[age][1] for age,_ in TARGETS]+[49]
    for depth,power in [(0,1)]+[(a,b) for a in (20,40,60) for b in (.5,1,2)]:
        surface = bridge(z,frac,depth,power) if depth else z
        d = curve(surface,s,p,DEPTHS)
        point = curve(surface,s,p,extra)
        print(depth,power,*(f'{v:.3f}' for arr in point for v in (arr.min(),arr.max())),
              *match(d,stack,.1),*match(d,stack,.25),flush=True)


if __name__=='__main__':
    main(Path(sys.argv[1]))
