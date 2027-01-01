"""Trial flow, missing-score sensitivity and citation locators. Public PMC XML only."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

from leaguecheck import clean

# Europe PMC citing subset with full XML retrieved on 1 January 2027.
CITING = """13429777 12699176 11771626 10965132 10209346 10070803 9893018 9908713
9803380 9319957 9169489 8948944 8358257 8182965 7026062 7200275 6932848 6424603
7965842 6940595 5097449 5434298 4280053 4522315 4281651""".split()


def sensitivity():
    # Table 1 completers and the withdrawals listed in Everitt et al.
    analyzed = (18, 19, 17)
    missing = (2, 2, 3)
    flow = [a + b for a, b in zip(analyzed, missing)]
    assert sum(flow) == 61 and sum(analyzed) == 54
    for i, drug in enumerate(('trazodone', 'diphenhydramine')):
        # Worst absolute shift in the raw contrast, in units of a common
        # within-arm bound on |mean missing score - mean observed score|.
        slope = Fraction(missing[i], flow[i]) + Fraction(missing[2], flow[2])
        print(drug, slope, 'bound for a 5-point assumption', round(5 * float(slope), 3))


def inspect(folder):
    def read(i):
        return ET.parse(folder / f'PMC{i}.xml')
    paper = read('13429777')
    for table in ('T1', 'T2'):
        rows = [[clean(c) for c in row] for row in
                paper.findall(f'.//table-wrap[@id="{table}"]//tr')][1:]
        print(table, [r for r in rows if 'Khazaie' in r[1]])
    print('D3', Counter(r[4] for r in rows), 'overall', Counter(r[-1] for r in rows))
    linked = 0
    for i in CITING:
        tree = read(i)
        refs = [r for r in tree.findall('.//ref')
                if re.search('23993464|insomnia treatment in the third trimester', clean(r), re.I)]
        if len(refs) != 1 or not refs[0].get('id'):
            raise ValueError(i)
        rid = refs[0].get('id')
        links = [x for x in tree.findall('.//body//xref') if rid in x.get('rid', '').split()]
        linked += bool(links)
        print(i, rid, len(links))
    print('references', len(CITING), 'with explicit body pointer', linked)


if __name__ == '__main__':
    sensitivity()
    inspect(Path(sys.argv[1]))
