"""Enumerate attainable placebo-contrast orders without expanding a 2^28 product."""
from itertools import combinations, permutations, product
from pathlib import Path
from math import prod
from statistics import mean
import sys
from order import PAIR, SPLIT, DRUGS, dl, extract, hashlib, openpyxl


def choices(f, j, drug):
    # A publication can be exchanged for the corresponding FDA estimate(s).
    # No world includes both forms of the same evidence.
    options = {}
    for k in sorted(set(f) | set(j)):
        if k[0] != drug or k in SPLIT:
            continue
        present = (j[k],) if k in j else ()
        alternative = tuple(f[x] for x in SPLIT) if k == PAIR else (f[k],)
        options[k[1]] = [present, alternative]
    for bits in product((0,1), repeat=len(options)):
        data = [v for key, bit in zip(options,bits) for v in options[key][bit]]
        if len(data) < 2:
            raise ValueError('Too few contrasts')
        yield data, tuple(key for key, bit in zip(options,bits) if bit)


def possible(scores):
    # Ascending. Choosing the lowest feasible value leaves maximal space above.
    for order in permutations(scores):
        last = float('-inf')
        for d in order:
            last = next((v for v in sorted(scores[d]) if v > last), None)
            if last is None:
                break
        else:
            yield order[::-1]


def fixed(data):
    return sum(g/s**2 for g,s in data)/sum(1/s**2 for _,s in data)


def audit(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != '1870eef01893ca6386caeed73b05c61a4d200f48cb5049c999d3f6b850680c97':
        raise ValueError('Unexpected S7 version')
    f,j = map(extract,openpyxl.load_workbook(path,read_only=True,data_only=True).worksheets[:2])
    assert set(j)-set(f) == {PAIR} and set(SPLIT) <= set(f)-set(j)
    sets = {d:list(choices(f,j,d)) for d in DRUGS}
    assert prod(map(len,sets.values())) == 2**28
    for name, estimate in [('DL',lambda x:dl(x)[0]), ('fixed',fixed), ('equal',lambda x:mean(g for g,_ in x))]:
        scores = {d:sorted(set(estimate(x) for x,_ in xs)) for d,xs in sets.items()}
        orders = list(possible(scores))
        gap = min(abs(x-y) for a,b in combinations(scores,2) for x in scores[a] for y in scores[b])
        assert gap > 1e-12
        print(name, len(orders), 'min gap', gap)
        for d in scores:
            print(d, round(min(scores[d]),6),round(max(scores[d]),6),
                  sorted({1+o.index(d) for o in orders}))
        print('stable',[(a,b) for a,b in permutations(scores,2) if min(scores[a]) > max(scores[b])])
        large = [(a,b) for a,b in combinations(scores,2)
                 if min(max(scores[a])-min(scores[b]),max(scores[b])-min(scores[a])) >= .01]
        print('reversible with .01 in each direction',large)
        if name == 'DL':
            print('worst shortfall from first', {d:round(max(0,max(max(scores[x]) for x in scores if x!=d)-min(scores[d])),6) for d in scores})


if __name__ == '__main__':
    audit(Path(sys.argv[1]))
