"""Count threshold crossings from ordered strain summaries."""
from itertools import product
from pathlib import Path
import numpy as np
import sys


def read(path):
    out = {}
    for line in Path(path).read_text().splitlines()[2:]:
        c,a,w,t,h,n,kind,*vals = line.split()
        out[int(c),int(a),int(w),int(t),float(h),int(n),kind] = np.array(vals,float)
    return out


def counts(values,threshold):
    return int(np.count_nonzero(values>threshold))


def extrema(x,y):
    # Counts are constant from each endpoint up to the next (strict exceedance).
    edges = np.unique(np.r_[0.,x,y])
    diffs = np.array([counts(y,e)-counts(x,e) for e in edges])
    return int(diffs.min()),int(diffs.max())


def summary(rows):
    print('cut n width tilt | ever then together: min and max count change, counts before and after at 0.01, 0.012, 0.014')
    for c,n in [(640,25),(512,25),(384,25),(640,32),(512,32),(384,32),(0,32)]:
        for w,t in product(range(3),(-15,0,15)):
            line = []
            for kind in ('ever','together'):
                x,y = [rows[c,a,w,t,.05,n,kind] for a in (0,3)]
                line.extend(extrema(x,y))
                for threshold in (.01,.012,.014):
                    line.extend([counts(x,threshold),counts(y,threshold)])
            print(c,n,w,t,*line)
    print('full 32 only: cut, counts of bidirectional changes across cutoffs, then with margin 0.0001')
    for c in (0,384,512,640):
        totals = []
        for margin,kind in product((0,.0001),('ever','together')):
            hits = 0
            for w,t in product(range(3),(-15,0,15)):
                x,y = [rows[c,a,w,t,.05,32,kind] for a in (0,3)]
                hits += int(np.any(y-x > 2*margin) and np.any(x-y > 2*margin))
            totals.append(hits)
        print(c,*totals)
    print('max absolute discrepancy between step sizes')
    print('%.10f'%max(abs(v-rows[c,a,w,t,.1,n,k]).max()
                       for (c,a,w,t,h,n,k),v in rows.items() if c==640 and h==.05))


if __name__ == '__main__':
    summary(read(sys.argv[1]))
