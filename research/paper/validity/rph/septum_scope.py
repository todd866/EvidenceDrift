"""Enumerate subgroup counts consistent with the published ITT margins."""
import csv
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from septum import tables, check


def feasible(n, k, e):
    if not (0 < k < n and 0 <= e <= n):
        raise ValueError((n, k, e))
    return range(max(0, e + k - n), min(k, e) + 1)


def contrasts(left, right):
    n, k, e = left
    m, j, f = right
    for a, b in product(feasible(*left), feasible(*right)):
        inside = F(a, k) - F(b, j)
        outside = F(e-a, n-k) - F(f-b, m-j)
        yield a, b, inside, outside, inside-outside


def inputs(root):
    itt, _ = tables(root)
    e, n, f, m = itt['Live birth']
    baseline = ET.parse(root/'rikken.xml').find('.//table-wrap')
    rows = [[' '.join(''.join(cell.itertext()).split()) for cell in row]
            for row in baseline.iter('tr')]
    [row] = [r for r in rows if r[0] == 'Subfertility']
    k, j = [int(s.split()[0]) for s in row[1:]]
    check(all(f'n = {count}' in cell for count, cell in zip((n,m), rows[0][1:], strict=True)),
          'baseline and outcome denominators differ')
    return (n,k,e), (m,j,f)


if __name__ == '__main__':
    arms = inputs(Path(sys.argv[1]))
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow('surgery_sub_births control_sub_births sub_rd other_rd interaction'.split())
    writer.writerows(contrasts(*arms))
