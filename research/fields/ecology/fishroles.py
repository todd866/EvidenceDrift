"""Bounds over integer household counts. No household records used."""
import hashlib
from itertools import product
from pathlib import Path
import sys
import pymupdf
import numpy as np
from scipy.optimize import LinearConstraint, milp, linprog

SHA = 'a08bbfa5f0528f151e11edbcd9e3b346f9a08d76feb7b682d2b84a37eddb5115'
# Table 2-4 sampled, reordered to match Tables 3-2 onward
BASE = [53,46,30,83,65,83, 52,49,24,99,68,94,145,87, 55,43,28,96,73,106,161,90]


def recover(values, cap):
    for n in range(cap, 0, -1):
        counts = np.rint(values*n/100).astype(int)
        if max(abs(100*counts/n-values)) <= .050001:
            return np.r_[n, counts]
    raise ValueError('incompatible rounding')


def read(path):
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != SHA:
        raise ValueError('unexpected PDF')
    rows = []
    with pymupdf.open(path) as doc:
        for page in doc:
            text = page.get_text()
            if '\nAll fish\n' not in text:
                continue
            values = np.array([float(v) for key in ('All fish','Salmon','Nonsalmon fish')
                               for v in text.split(key+'\n')[1].splitlines()[:5]])
            row = recover(values, BASE[len(rows)])
            if row[0] != BASE[len(rows)]:
                print('PDF page', page.number+1, BASE[len(rows)], '->', row[0])
            rows.append((row,values))
    assert len(rows) == len(BASE)
    return rows


def designs(closed):
    # use, attempt, harvest, receive, give
    states = [(u,a,h,r,g) for u,a,h,r,g in product(range(2),repeat=5)
              if h <= a and max(h,r,g) <= u and (not closed or u == max(h,r))]
    return np.array([(1, *map(max, s, t), *s, *t) for s,t in product(states,repeat=2)]).T


def targets(M):
    _,u,a,h,r,g,us,ats,hs,rs,gs,un,atn,hn,rn,gn = M
    return dict(empty_received=(a-h)*r, no_attempt_received=(1-a)*r,
                caught_received=h*r, gave_received=g*r,
                caught_one_received_other=hs*(1-hn)*rn+hn*(1-hs)*rs,
                gave_own_received_other=hs*gs*(1-hn)*rn+hn*gn*(1-hs)*rs,
                failed_salmon_received=(ats-hs)*rs)


def bound(M, row, cost):
    def minimize(c):
        sol = milp(c, integrality=1, constraints=LinearConstraint(M,row,row),
                   options={'mip_rel_gap':0})
        if not sol.success:
            raise ValueError(sol.message)
        w = np.rint(sol.x).astype(int)
        assert min(w) >= 0 and np.array_equal(M@w,row) and abs(c@w-sol.fun)<1e-5
        return c@w
    return np.array([minimize(cost), -minimize(-cost)])


def percent(M, values, cost):
    A = M[1:]
    def solve(c):
        sol = linprog(c, A_ub=np.vstack([A,-A]), b_ub=np.r_[values,-values]+.05,
                      A_eq=M[:1], b_eq=[100])
        assert sol.success
        return sol.fun
    return np.array([solve(cost), -solve(-cost)])


def report(path):
    rows, values = zip(*read(path))
    print('sampled',sum(BASE),'compatible',sum(row[0] for row in rows))
    print('all, salmon, nonsalmon | use attempt harvest receive give')
    print(np.sum(rows,axis=0)[1:].reshape(3,5))
    for closed in [False, True]:
        M = designs(closed)
        print('closed',closed)
        for label,c in targets(M).items():
            bands = np.array([bound(M,row,c) for row in rows])
            shares = np.array([percent(M,v,c) for v in values])
            print(label,*bands.sum(axis=0),'positive lower',sum(bands[:,0]>0),
                  'mean %% %.2f..%.2f' % tuple(abs(shares.mean(axis=0))))


if __name__ == '__main__':
    report(sys.argv[1])
