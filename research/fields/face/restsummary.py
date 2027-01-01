"""Paired changes with identical boundary conditions and time steps."""
import sys
import numpy as np


def read(path):
    out = {}
    with open(path) as source:
        next(source)
        next(source)
        for line in source:
            scan,a,edge,k,h,*vs = line.split()
            key = scan,edge,int(k),float(h),int(a)
            if key in out:
                raise ValueError('duplicate run')
            out[key] = np.array(vs,dtype=float)
    return out


def pairs(rows,h):
    for (scan,edge,k,step,a),base in rows.items():
        if step == h and a == 0:
            alt = rows[scan,edge,k,h,3]
            change = 100*(alt[[2,3,6,7,8,9,10,11,12,13,14,15]]/base[[2,3,6,7,8,9,10,11,12,13,14,15]]-1)
            yield (scan,edge,k),change,base[-1],alt[-1]


if __name__ == '__main__':
    rows = read(sys.argv[1])
    print('scan support stiffness pctForce pctImpulse pctFront pctRear pctMaxRear pctRear50 pctRear100 pctRear150 pctRear200 pctRear250 pctRear300 pctRear350 time99Base time99Projected')
    for key,vals,a,b in pairs(rows,.05):
        print(*key,*(f'{x:.3f}' for x in vals),a,b)
    delta = [np.abs(a[1]-b[1]) for a,b in zip(pairs(rows,.1),pairs(rows,.05),strict=True)]
    print('largest step differences in percentage points',*(f'{x:.5f}' for x in np.max(delta,axis=0)))
    print('max last force and energy gap',*np.max(list(rows.values()),axis=0)[4:6])
