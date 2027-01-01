"""Aggregate audit of Fig 4d/e. Pass the public source workbook as argument."""
import hashlib
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import openpyxl
from scipy.stats import ttest_ind

URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC13402668.1/41467_2026_73163_MOESM6_ESM.xlsx"
path = Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest() == (
    "e37ff32340425b1eaaf2156c4a2f3bc70c8033cc649c111a4a553fb1c375d1b6")
book = openpyxl.load_workbook(path, read_only=True, data_only=True)
checks = []
for sheet, order in [('Fig4d', [1, 4, 0, 3, 2, 5]), ('Fig4e', [0, 3, 1, 4, 2, 5])]:
    rows = list(book[sheet].values)
    assert len(rows) - 2 == (272 if sheet == 'Fig4d' else 301)
    for hr, reference in zip(['ER+Her2+', 'ER+Her2-'], rows[11:13]):
        assert reference[10] == hr
        groups = {k: defaultdict(list) for k in ['LFS', 'Non LFS']}
        for h, label, key, *values in rows[2:]:
            if h == hr:
                assert key is not None and np.isfinite(values[:6]).all()
                groups[label][key].append(values[:6])
        a, b = groups.values()
        assert not a.keys() & b.keys()
        print(sheet, hr, 'fields/sample counts per group',
              [(sum(map(len, g.values())), len(g)) for g in (a, b)])
        field = [np.vstack(list(g.values())) for g in (a, b)]
        sample = [np.stack([np.mean(v, axis=0) for v in g.values()]) for g in (a, b)]
        pf, ps = [ttest_ind(*pair, equal_var=False).pvalue for pair in (field, sample)]
        df, ds = [x.mean(0) - y.mean(0) for x, y in (field, sample)]
        for j, i in enumerate(order):
            assert float(f'{pf[i]:.3g}') == reference[11+j]
            print(rows[10][11+j], 'P field/sample and LFS-minus-control means',
                  *(f'{x:.5g}' for x in (pf[i], ps[i], df[i], ds[i])))
            checks.append([pf[i] < .05, ps[i] < .05, df[i]*ds[i] > 0,
                           pf[i] < .05 <= ps[i]])
print('field below, sample below, same direction, lost', np.sum(checks, axis=0))
