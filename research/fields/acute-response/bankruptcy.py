"""Screening is deliberately permissive. Only the focal tables have verified columns."""
from fractions import Fraction as F
from math import factorial, log
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

IDS = """
10176124 10208571 10241835 10329128 10353197 10431668 10437782 10450410
10491562 10492940 10520386 10547110 10618880 10625280 10641081 10644848
10681851 10765934 10790993 10803319 10826871 10827941 10848304 10853285
10877620 10978009 10986122 10989516 11032518 11060070 11078323 11088374
11143713 11157587 11174068 11193353 11194007 11216289 11225233 11230088
11295665 11362096 11363076 11391155 11413339 11470879 11492539 11538564
11547102 11548924 11584824 11584925 11609317 11624259 11671709 11687248
11707719 11736938 11769904 11781513 11802485 11806888 11822348 11894670
11907661 11932939 11933209 11933622 11933992 11936935 12030625 12094644
12104912 12109922 12121569 12138721 12140977 12154407 12161434 12169210
12186466 12188330 12242040 12260713 12266803 12333265 12374907 12392137
12436947 12438126 12438905 12443787 12468086 12516241 12535706 12551533
12558787 12570955 12590456 12619166 12625723 12635656 12662818 12701539
12713262 12721987 12754579 12783257 12809237 12822042 12869338 12883578
12894052 12896039 12922213 12949141 12996023 13032716 13111808 13112772
13155512 13156691 13156785 13172270 13177031 13214440 13215970 13257694
13283041 13285435 13311614 13332590 13347005 13359048 13362515 13386045
13409012 13436818 13455406 13470027 13470265 13473420 13486873 13490685
13525320 13563817 13565456 13582445 13586789 13635201 13647492 13687629
13712598 13739140 13752902 13773325 13782091 13796484 13804354 13805405
13809436 13841921 13855293 13882515 9837935 9981710""".split()


def clean(c):
    return ' '.join(''.join(c.itertext()).split()).replace('−','-').replace('–','-').replace('—','-')


def count(s):
    m = re.fullmatch(r'(\d{1,3}(?:[, ]\d{3})+|\d+)(?:\s*\(\s*\d+(?:\.\d+)?\s*%?\s*\))?', s)
    if m:
        return int(re.sub('[, ]', '', m[1]))


def width(s):
    m = re.fullmatch(r'(\d+\.\d+)\s*[(\[]\s*(\d+\.\d+)\s*(?:-|,|to)\s*(\d+\.\d+)\s*[)\]]\**', s)
    if m:
        _, l, h = m.groups()
        lo = float(l)-.5*10**-len(l.split('.')[1])
        hi = float(h)+.5*10**-len(h.split('.')[1])
        if 0 < lo < hi:
            return (3.92/log(hi/lo))**2


def screen(folder):
    pairs, flags = [], []
    for pmc in IDS:
        t = ET.parse(folder / f'PMC{pmc}.xml')
        for tab in t.findall('.//table-wrap'):
            rows = [[clean(c) for c in r] for r in tab.findall('.//tr')]
            if not re.search('OR|[Oo]dds [Rr]atio', ' '.join(sum(rows[:3], []))):
                continue
            for n, row in enumerate(rows):
                for i in range(3, len(row)):
                    a, b = map(count, row[i-2:i])
                    req = width(row[i])
                    if not (a and b and req):
                        continue
                    loc = (pmc, tab.get('id'), n, i)
                    pairs.append(loc)
                    if req > a*b/(a+b):
                        flags.append(loc)
    for items in (pairs, flags):
        print('articles, tables, cells', len({p[0] for p in items}),
              len({p[:2] for p in items}), len(items))
    print('triage only', flags)


def focal(path):
    tree = ET.parse(path)
    entries, hits = {}, []
    for table in (2, 3, 4):
        tab = tree.find(f'.//table-wrap[@id="zoi260583t{table}"]')
        rows = [[clean(c) for c in r] for r in tab.findall('.//tr')]
        for i, row in enumerate(rows):
            if row[0] != 'Yes':
                continue
            assert rows[i+1][0] == 'No'
            name = rows[i-1][0][:-1]  # remove the footnote letter
            a, b = map(count, row[1:3])
            entries[table, name] = (a, b)
            for j, estimate in enumerate(row[3:]):
                req = width(estimate.rstrip('cde'))
                assert req is not None
                if req > (a+b)/4:
                    hits.append((table, name, j, req))
    assert len(entries) == 15
    for t, name in entries:
        assert entries[2, name] == tuple(x+y for x,y in zip(entries[3, name], entries[4, name]))
    print('violations of quarter bound', hits)
    assert entries[2, 'Bankruptcies'] == (42, 78)
    assert [v[:3] for v in hits] == [(2, 'Bankruptcies', j) for j in range(2)]
    # Exact conservative check: exp(.352) > 1.35/.95. Hence even the
    # widest log interval after rounding requires more than 120/4.
    x = F('.352')
    assert sum(x**k/factorial(k) for k in range(6)) > F(135, 95)
    assert (F('3.92')/x)**2 > 120/4


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    focal(folder / 'PMC13409012.xml')
    if '--screen' in sys.argv:
        screen(folder)
