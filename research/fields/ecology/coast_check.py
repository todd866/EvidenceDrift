"""Recompute PP13B Table 4 from Table 3 with ties and missing values explicit."""
import csv
from pathlib import Path
from statistics import correlation, median


def ranks(xs):
    return [sum((y < x) + (y <= x) for y in xs) / 2 + .5 for x in xs]


def coefficient(rows, a, b, ranked=True):
    x, y = zip(*[(float(r[a]), float(r[b])) for r in rows if '-' not in (r[a], r[b])])
    return len(x), correlation(ranks(x), ranks(y)) if ranked else correlation(x, y)


with Path(__file__).with_name('pp13b.tsv').open() as f:
    rows = list(csv.DictReader(f, delimiter='\t'))
classified = [r for r in rows if r['intensity'] != '-']
assert len(rows) == len({r['aggregate'] for r in rows}) == 19 and len(classified) == 16
assert ranks([4, 3, 3, 6]) == [3, 1.5, 1.5, 4]
print('Table 4 | printed | pairwise n, rho | complete n, rho | Table 5 pairwise n, rho | pairwise Pearson r')
columns = ['ms', 'fauna', 'lithic', 'pigment', 'shell']
printed = [[], [.78], [.67, .78], [.48, .77, .84], [.68, .46, .63, .41]]
for i, a in enumerate(columns):
    for b, p in zip(columns[:i], printed[i], strict=True):
        print(b, a, f'{p:.2f}', end=' ')
        for sample in (rows, [r for r in rows if r['ms'] != '-'], classified):
            n, rho = coefficient(sample, b, a)
            print(f'{n} {rho:.4f}', end=' ')
        print(f"{coefficient(rows, b, a, False)[1]:.4f}")
print('n habitat layers | median fauna lithic pigment shell')
for sample in (classified, [r for r in rows if r['km'] != '?']):
    for key in ('both', 'rock', 'none'):
        subset = [r for r in sample if r['habitat'] == key]
        print(len(sample), key, len(subset), *(median(int(r[c]) for r in subset) for c in columns[1:]))

# Distinguish the effect of mixed habitat from distance at this cave.
assert sum(r['intensity'] == 'dense' for r in classified) == 3
assert {r['aggregate'] for r in rows if (r['habitat'] == 'both') != (r['km'] == '1-2')} == {'Truncation Fill'}
assert min(int(r['lithic']) for r in classified if r['intensity'] == 'dense') == 75
assert max(int(r['lithic']) for r in classified if r['intensity'] != 'dense') == 2863
for r in classified:
    assert (r['habitat'] == 'both') == (r['km'] == '1-2') == (r['intensity'] == 'dense')
# Cross-check rank stability without choosing rows by agreement.
for a, b in [('lithic', 'pigment'), ('fauna', 'shell')]:
    loo = [coefficient(rows[:i] + rows[i+1:], a, b)[1] for i in range(len(rows))]
    print(a, b, 'omit one', round(min(loo), 4), round(max(loo), 4))
