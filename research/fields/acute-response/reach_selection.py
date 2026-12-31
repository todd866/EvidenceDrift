"""Synthetic equal-risk cells. Expected top-half training yield, no patient data."""
import numpy as np
from scipy.stats import binom

def expected_hits(cells, copies, risk):
    # Each cell has equally many target observations and copies-1 other blocks.
    # For every level j, count how many cells have at least j events.
    # Sum over j of min(number reaching j, number selected).
    k = cells // 2
    assert cells == 2*k and 672 % k == 0
    size = copies * (672 // k)
    q = binom.sf(np.arange(size), size, risk)
    pooled = sum(binom.sf(i, cells, q).sum() for i in range(k))
    # Conditional on pooled counts, each block has the same expected share.
    return pooled / copies

if __name__ == '__main__':
    p = .117
    print('published rounded contrast',672*(.124-.117))
    print('new target sample, either fit',672*p)
    for cells in (2,4,8,16):
        values = [expected_hits(cells,m,p) for m in (1,2,5,10,20)]
        assert all(a>b for a,b in zip(values,values[1:]))
        print('cells',cells,'hits for 1/2/5/10/20 blocks',np.round(values,4),
              'excess vs 10',round(values[0]-values[3],4))
    # Independent identity for two bins, E[max(X,Y)] = E[X] + E|X-Y|/2.
    x = np.arange(673)
    w = binom.pmf(x,672,p)
    assert abs(expected_hits(2,1,p)-672*p-w@np.abs(x[:,None]-x)@w/2)<1e-8
    for p in (.05,.10,.15,.20):
        print('four cells at risk',p,'excess vs 10',
              round(expected_hits(4,1,p)-expected_hits(4,10,p),4))
