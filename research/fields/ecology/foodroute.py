"""Reconstruct tests of access using aggregate counts in Supplementary Table S1."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from sys import argv
from xml.etree import ElementTree
from zipfile import ZipFile


def counts(path):
    assert sha256(path.read_bytes()).hexdigest() == 'd3d0a8d4acd5c3dc4bfc3074a19ee470ccf429e20f2616c823b941dfacbab553'
    with ZipFile(path) as z:
        table = ElementTree.fromstring(z.read('word/document.xml')).find('.//{*}tbl')
    def number(cell):
        text = ''.join(t.text or '' for t in cell.findall('.//{*}t')).strip()
        return 0 if text == '–' else int(text.split()[0])
    rows = [[number(row.findall('{*}tc')[i]) for i in [2,3,5,6]]
            for row in table.findall('{*}tr')[5:]]
    assert len(rows)==11 and list(map(sum,zip(*rows[:-1])))==rows[-1]
    return rows[:-1]


def route(mutual, solo, away, toward):
    # Positive net means more trials end with exclusive access than started there.
    changed = away + toward
    net = away - toward
    end = solo + net
    return changed, net, end, away/end, toward/(mutual+solo-end)


def compatible(tenths, n):
    return [k for k in range(n+1) if (2*tenths-1)*n <= 2000*k < (2*tenths+1)*n]


def audit(rows):
    a,b,c,d = map(sum,zip(*rows))
    print('S1 mutual close/far and solo close/far',a,b,c,d)
    print('rounded percentages and possible numerators at 239,240')
    for t in (259,96,284,71):
        print(t/10,compatible(t,239),compatible(t,240))
    print('condition | changes, net, final solo, fraction redirected among final solo and mutual')
    for label, inputs in [('close',(120,120,a,c)),('far',(119,120,b,d)),
                          ('far plus one',(119,120,b+1,d)),('pooled',(239,240,a+b,c+d)),
                          ('pooled plus one',(239,240,a+b+1,c+d))]:
        print(label,'%d %d %d %.4f %.4f' % route(*inputs))
    diff = [(x-z)-(y-w) for x,y,z,w in rows]
    print('close minus far net count histogram',sorted(Counter(diff).items()))
    print('leave one out',sorted(sum(diff)-v for v in diff))
    for extra in [0,1]:
        gaps = []
        for i,row in enumerate(rows):
            if extra and (not row[1] or row[1]>=11):
                continue
            altered = [x-extra*(j==i) for j,x in enumerate(diff)]
            gaps.append((sum(altered),min(sum(altered)-v for v in altered)))
        print('extra far change among active four',extra,'(gap,minimum leave-one-out)',sorted(set(gaps)))
    # Added changes near the lever consist of net movement plus twice the reverse movement.
    print('extra close changes, cancellation term',a+c-b-d,2*(c-d))


if __name__ == '__main__':
    audit(counts(Path(argv[1])))
