"""Audit Zenodo v2. Python 3.12+, pymupdf 1.28.2 and pypdf 7.4.2."""
import hashlib
import io
import logging
from pathlib import Path
import re
import sys
from urllib.request import urlopen

import pymupdf
import pypdf

URL = ('https://zenodo.org/api/records/17762196/files/Cuijpers_Meta-analysis%20long%20term'
       '%20effects%20therapy%20for%20depression_Supplementary%20information-v2.pdf/content')
raw = Path(sys.argv[1]).read_bytes() if len(sys.argv) > 1 else urlopen(URL, timeout=90).read()
assert hashlib.sha256(raw).hexdigest() == '06ea7ade152543e06ed7473bb805db302885d57a31c33078338448e07e911510'
logging.getLogger('pypdf').setLevel(logging.ERROR)
a = pymupdf.open(stream=raw, filetype='pdf')
b = pypdf.PdfReader(io.BytesIO(raw))


def extract(read, section, start, stop):
    rows = []
    for page in range(start, stop+1):
        for line in read(page-1).splitlines():
            t = line.replace('[', '').replace(']', '').replace(';', '').replace(',', '.').split()
            if len(t) < 6 or not t[0].replace('.', '').isdigit():
                continue
            if section in ('G','L'):
                assert len(t) == 7
                t.pop()
            else:
                width = 7 if section == 'H' else 6
                if len(t) == width + 1:
                    assert len(rows) % 521 == 0
                    assert float(t.pop(0 if section == 'H' else 1)) == (1 + len(rows)//521)/4
                else:
                    assert len(rows) % 521
                if section == 'H':
                    t.pop(2)  # standard error
            assert len(t) == 6 and int(t[0]) == len(rows) % 521, (page, t)
            rows.append(tuple(map(float, t[1:])))
    assert len(rows) == (2084 if section in ('H','M') else 521)
    return rows


for section, start, stop in [('G',35,42), ('H',43,73), ('L',76,83), ('M',84,114)]:
    rows = extract(lambda i: a[i].get_text(sort=True), section, start, stop)
    assert rows == extract(lambda i: b.pages[i].extract_text(extraction_mode='layout'), section, start, stop)
    null = int(section in ('L','M'))
    for j in range(0,len(rows),521):
        grid = rows[j:j+521]
        same = sum(r[1:3] == r[3:] for r in grid)
        print(section, j//521+1, 'identical', same, 'of 521')
        for k in (1,3):
            above = [i for i,r in enumerate(grid) if r[k] > null]
            print('CI' if k == 1 else 'PI', 'strictly above null', len(above), 'range', above[:1], above[-1:])
        print('0,52,133,260', *(grid[i] for i in (0,52,133,260)))
        if section == 'M':
            print('last compatible with lower > 1 after rounding', max(i for i,r in enumerate(grid) if r[1]>=1))

# Conditional diagnostic only. Same 1.96 multiplier on log scale.
from math import log, sqrt


def extra_sd(row, sign):
    _, lo, hi, pl, pu = row
    e = sign * .005
    w_pi = log((pu+e)/(pl-e))
    w_ci = log((hi-e)/(lo+e))
    return sqrt(max(0, w_pi**2 - w_ci**2))/3.92


for name, first_page, last_page in [('L',76,83), ('M',84,114)]:
    table = extract(lambda i: a[i].get_text(sort=True), name, first_page, last_page)
    r = table[-521+52]
    print(name, 'week 52, last block, extra SD envelope', *(round(extra_sd(r,s),6) for s in (-1,1)))
    if name == 'M':
        lower = [x[1] for x in table[-521:]]
        assert all(x>1 for x in lower[:102]) and all(x==1 for x in lower[102:157])
        assert all(x<1 for x in lower[157:])

# Public abstract checks. No participant records.
import json
for pmid, checks in [('25331992', ['10.1% v. 25.0%', '0.40']),
                     ('31017076', ['30.3%', '26.2%', '0.39', 'since the 1-year follow-up'])]:
    url = ('https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:'
           + pmid + '%20AND%20SRC:MED&resultType=core&format=json')
    record = json.load(urlopen(url, timeout=45))['resultList']['result'][0]
    assert record['id'] == pmid and all(x in record['abstractText'] for x in checks)
    print('verified abstract', pmid)
assert 'Wuthrich' in a[24].get_text() and '8 years' in ' '.join(a[23].get_text().split())
