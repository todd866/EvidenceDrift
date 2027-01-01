"""Recheck flagged halves of six reviews using the PMC XML from LEAGUECHECK."""
from itertools import combinations
from pathlib import Path
import re
from statistics import median
import sys
import xml.etree.ElementTree as ET

from leaguecheck import clean, scan

PAPERS = ('10585267', '10988162', '13243028', '13429777', '8112003', '8281269')
NUM = r'(-?\d+\.?\d*)'
CELL = re.compile(NUM + r'\s*[\[(]\s*' + NUM + r'\s*(?:,|to|;|-)\s*' + NUM + r'\s*[\])]')
# Figure 4A on p. 460, manual transcription of the only intervals excluding zero.
FOREST = {'Diphenhydramine': (-2.5, -0.20), 'Trazodone': (-2.7, -0.41)}


def prevention(names, cells):
    def contrast(i, j):
        return cells[i, j][0] if i < j else -cells[j, i][0]

    indices = range(len(names))
    placebo = names.index('Placebo')
    excluded = set()
    suspects = []
    for (i, j), (x, lo, hi) in cells.items():
        if placebo in (i, j):
            drug = names[j if i == placebo else i]
            if j == placebo:
                lo, hi = -hi, -lo
            if lo > 0 or hi < 0:
                excluded.add(drug)
            if drug in FOREST:
                print(drug, 'table', (lo, hi), 'figure', FOREST[drug])
        via = median(contrast(i, k) + contrast(k, j) for k in indices if k not in (i, j))
        if abs(x - via) > 0.08 and abs(x + via) < 0.03:
            suspects.append((names[i], names[j], x, round(via, 4)))
    print('zero exclusion disagreements', sorted(excluded.symmetric_difference(FOREST)))
    print('possible sign reversals', len(suspects), suspects)


def check(folder):
    halves = count = 0
    for paper in PAPERS:
        doc = ET.parse(folder / f'PMC{paper}.xml')
        for table in doc.findall('.//table-wrap'):
            for side, n, add, mul, names, _ in scan(table):
                if not (add and mul):
                    continue
                rows = [[clean(c) for c in row] for row in table.findall('.//tr')]
                if len(rows) == n + 1:
                    rows = [row[1:] for row in rows[1:]]
                cells = {}
                for i, j in combinations(range(n), 2):
                    s = rows[i][j] if side == 'upper' else rows[j][i]
                    match = CELL.fullmatch(s)
                    if not match:
                        raise ValueError((paper, table.get('id'), side, s))
                    x, lo, hi = cells[i, j] = tuple(map(float, match.groups()))
                    if lo > hi or not lo <= x <= hi:
                        print(paper, 'reversed' if lo > hi else 'outside', names[i], names[j], s)
                print(paper, table.get('id'), side, len(cells))
                halves += 1
                count += len(cells)
                if paper == '13429777' and clean(table).startswith('Table 3A') and side == 'upper':
                    prevention(names, cells)
    print('halves', halves, 'cells', count)


if __name__ == '__main__':
    check(Path(sys.argv[1]))
