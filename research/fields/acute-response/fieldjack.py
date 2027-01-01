"""Pass the unchanged source workbook linked in FIELDJACK.md. Aggregate output only."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import sys

import numpy as np
import openpyxl
from scipy.stats import t, ttest_ind


def summaries(blocks):
    sizes = np.array([len(x) for x in blocks])[:, None]
    sums = np.array([np.sum(x, axis=0) for x in blocks])
    mean = sums.sum(0) / sizes.sum()
    omitted = (sums.sum(0) - sums) / (sizes.sum() - sizes)
    k = len(blocks)
    variance = (k - 1) / k * np.square(omitted - omitted.mean(0)).sum(0)
    return mean, omitted, variance, sums / sizes


def compare(a, b):
    x, y = np.vstack(a), np.vstack(b)
    mx, lx, vx, sx = summaries(a)
    my, ly, vy, sy = summaries(b)
    diff = mx - my
    np.testing.assert_allclose(diff, x.mean(0) - y.mean(0))
    df = (vx + vy)**2 / (vx**2 / (len(a)-1) + vy**2 / (len(b)-1))
    jack = 2 * t.sf(abs(diff) / np.sqrt(vx + vy), df)
    stable = (np.vstack([lx - my, mx - ly]) * diff > 0).all(0)
    same = (sx.mean(0) - sy.mean(0)) * diff > 0
    return (ttest_ind(x, y, equal_var=False).pvalue, jack,
            ttest_ind(sx, sy, equal_var=False).pvalue, stable, same)


def allocations(a, b):
    # Each row selects one possible first group of whole samples.
    pool = a + b
    k, n = len(a), len(pool)
    choose = np.array(list(combinations(range(n), k)))
    mask = np.zeros((len(choose), n))
    mask[np.arange(len(mask))[:, None], choose] = 1
    count = np.array([len(v) for v in pool])[:, None]
    sums = np.array([np.sum(v, axis=0) for v in pool])
    squares = np.array([np.square(v).sum(0) for v in pool])

    def welch(size, total, ss):
        def stats(m):
            num = m @ size
            mean = (m @ total) / num
            return mean, ((m @ ss)/num - mean**2)/(num-1), num
        x, vx, nx = stats(mask)
        y, vy, ny = stats(1-mask)
        df = (vx+vy)**2 / (vx**2/(nx-1) + vy**2/(ny-1))
        return 2*t.sf(abs(x-y)/np.sqrt(vx+vy), df)

    means = sums/count
    return (welch(count, sums, squares), welch(np.ones_like(count), means, means**2))


path = Path(sys.argv[1])
assert sha256(path.read_bytes()).hexdigest() == (
    'e37ff32340425b1eaaf2156c4a2f3bc70c8033cc649c111a4a553fb1c375d1b6')
book = openpyxl.load_workbook(path, read_only=True, data_only=True)
results = []
rates = []
exact = []
for sheet, n, start, col in [('Fig4d', 272, 11, 10), ('Fig4e', 301, 11, 10),
                             ('Fig5c', 156, 11, 10), ('Fig5d', 211, 12, 11)]:
    rows = list(book[sheet].values)
    assert len(rows) == n + 2
    panel4 = sheet.startswith('Fig4')
    order = [1, 4, 0, 3, 2, 5] if sheet == 'Fig4d' else [0, 3, 1, 4, 2, 5]
    pairs = ([(h, 'LFS', 'Non LFS') for h in ['ER+Her2+', 'ER+Her2-']] if panel4
             else [(None, a, b) for a, b in combinations(
                 ['DCIS N0', 'IDC N0', 'IDC N1/N2/N3'], 2)])
    for j, (hr, a, b) in enumerate(pairs):
        groups = {a: defaultdict(list), b: defaultdict(list)}
        for first, second, key, *values in rows[2:]:
            label = second if panel4 else first
            if label in groups and (not panel4 or first == hr):
                assert key and np.isfinite(values[:6]).all()
                groups[label][key].append(values[:6])
        assert not groups[a].keys() & groups[b].keys()
        blocks = [list(group.values()) for group in groups.values()]
        field, jack, equal, stable, same = compare(*blocks)
        copied, j2, e2, s2, m2 = compare(*[[v * 2 for v in g] for g in blocks])
        np.testing.assert_allclose([jack, equal], [j2, e2], atol=1e-12)
        assert np.array_equal([stable, same], [s2, m2])
        null = allocations(*blocks)
        np.testing.assert_allclose([null[0][0], null[1][0]], [field, equal], atol=1e-12)
        # Reassign whole labels, ordering by extremeness of the field Welch p.
        exact.append(np.mean(null[0] <= null[0][0] * (1 + 1e-10), axis=0))
        rates.append(np.mean(np.array(null) < .05, axis=1))
        print('allocations', len(null[0]), rates[-1].mean(1))
        reference = rows[start+j]
        assert reference[col] == (hr or f'{a} vs {b}')
        flags = np.array([field < .05, jack < .05, equal < .05, stable, same, copied < .05])
        results.append(flags)
        print(sheet, hr or reference[col], [len(g) for g in blocks], flags.sum(1), 'randomisation', sum(exact[-1] < .05))
        for idx, i in enumerate(order, 1):
            p = reference[col+idx]
            assert float(f'{field[i]:.3g}') == p or (not panel4 and round(field[i], 3) == p)
            print(rows[start-1][col+idx], *(f'{z[i]:.5g}' for z in (field, jack, equal)),
                  'stable' if stable[i] else 'unstable')
for label, subset in [('4', results[:4]), ('5', results[4:]), ('all', results)]:
    flags = np.hstack(subset)
    print(label, flags.sum(1), 'field-only vs jack', sum(flags[0] & ~flags[1]),
          'jack-only vs field', sum(flags[1] & ~flags[0]))
for label, part in [('4', rates[:4]), ('5', rates[4:]), ('all', rates)]:
    print('allocation rate', label, np.hstack(part).mean(1))
print('randomisation below', (np.array(exact) < .05).sum())
