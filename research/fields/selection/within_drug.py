"""Run with Turner's S1 Stata file. Equal weight per product, conditional on both outcomes."""
from fractions import Fraction
from math import comb
from collections import defaultdict
from pathlib import Path
import sys
import pandas as pd
from verify import check


def contrasts(d, endpoint, merge=False):
    key = d.drug.astype(str)
    if merge:
        key = key.replace({'paroxetine_CR': 'paroxetine', 'venlafaxine_XR': 'venlafaxine'})
    table = {}
    distribution = {Fraction(0): 1}
    for name, rows in d.groupby(key):
        rates = []
        for label in ('positive', 'negative'):
            cells = rows.loc[rows.fda_pos_neg == label, endpoint]
            assert len(cells) and cells.isin([0, 1]).all()
            rates.append(Fraction(int(cells.sum()), len(cells)))
        table[name] = rates[0] - rates[1]
        # Under exchangeability, allocate the observed number of successes
        # uniformly within each product, preserving both margins.
        a = int((rows.fda_pos_neg == 'positive').sum())
        b = len(rows)-a
        m = int(rows[endpoint].sum())
        new = defaultdict(int)
        for j in range(max(0, m-b), min(a, m)+1):
            gap = Fraction(j, a) - Fraction(m-j, b)
            for previous, count in distribution.items():
                new[previous+gap] += count * comb(a,j) * comb(b,m-j)
        assert sum(new.values()) == sum(distribution.values()) * comb(a+b,m)
        distribution = new
    observed = sum(table.values())
    assert observed in distribution
    assert sum(k*v for k,v in distribution.items()) == 0
    print('conditional absolute tail', sum(v for k,v in distribution.items()
                                           if abs(k) >= abs(observed))/sum(distribution.values()))
    return table


def summary(table):
    xs = list(table.values())
    wins = sum(x > 0 for x in xs)
    losses = sum(x < 0 for x in xs)
    n = wins + losses
    loo = [(sum(xs)-x)/(len(xs)-1) for x in xs]
    print('positive/tie/reverse', wins, len(xs)-n, losses,
          'gap pp %.2f, leave-one-out %.2f to %.2f' %
          (100*sum(xs)/len(xs), 100*min(loo), 100*max(loo)))
    print('ties', sorted(k for k,v in table.items() if v == 0))


if __name__ == '__main__':
    path = Path(sys.argv[1])
    check(path)
    df = pd.read_stata(path)
    for endpoint in ['published', 'tparent']:
        for merge in [False, True]:
            t = contrasts(df, endpoint, merge)
            assert len(t) == (14 if merge else 16)
            print(endpoint, 'merged' if merge else 'separate')
            summary(t)
        for cohort, group in df.groupby('cohort_txt', observed=True):
            print(endpoint, cohort)
            summary(contrasts(group, endpoint))
