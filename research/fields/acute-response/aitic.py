"""Aggregate-only AITIC v1 audit. Input: the published AITIC.xlsx workbook."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from sys import argv
from xml.etree import ElementTree as ET
from zipfile import ZipFile

f = Path(argv[1])
assert sha256(f.read_bytes()).hexdigest() == '88ba26bd51620f7ad80ef3b260cdbe58821d2229bb4d410984b5a666d7d395c6'


def rows():
    with ZipFile(f) as z:
        strings = [''.join(s.itertext()) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        for _, row in ET.iterparse(z.open('xl/worksheets/sheet2.xml')):
            if not row.tag.endswith('}row'):
                continue
            r = {}
            for e in row.findall('{*}c'):
                k = e.get('r').rstrip('0123456789')
                v = e.findtext('{*}v')
                if v is not None and k in 'ABCEFGHIJKLMNOPRTY':
                    r[k] = strings[int(v)] if e.get('t') == 's' else v
            row.clear()
            if r:
                yield r


h, *data = rows()
assert len(data) == len({r['A'] for r in data}) == 31301
assert [h[k] for k in 'KLMNO'] == [
    'Standard strategy recall', 'AI strategy recall', 'Global recall',
    'Standard strategy Cancer', 'AI strategy Cancer']
for r in data:
    assert all(r[k] in ('Yes','No') for k in 'KLMNO')
    assert r['F'] in ('DM', 'DBT')
    assert r.get('P') in (None, 'Invasive Carcinoma', 'In-situ Carcinoma')
    if 'P' in r:
        assert r['R'] in ('I','II','III') and r['T'] in ('pN0','pN1','pN2','pN3')
    for slot in 'IJ':
        assert (r[slot] == 'NULL') == (int(r['C']) < 8) == (r['B'] == 'Low')
    for flag, case, slots in [('K','N','GH'), ('L','O','IJ')]:
        assert (r[flag] == 'Yes') == any(r[k] == 'Recall' for k in slots)
        assert (r[case] == 'Yes') == (r[flag] == 'Yes' and 'P' in r)
    assert ('P' in r) == ('Yes' in (r['N'],r['O']))


def summary(group):
    inv = [r for r in group if r.get('P') == 'Invasive Carcinoma']
    high = sum(r['R'] == 'III' for r in inv)
    nodes = sum(r['T'] != 'pN0' for r in inv)
    either = sum(r['R'] == 'III' or r['T'] != 'pN0' for r in inv)
    return len(group), sum('P' in r for r in group), len(inv), high, nodes, either


# Counts are mutually exclusive within modality.
expected = {
    ('DM','L'): (725,36,21,5,1,5), ('DM','K'): (487,7,4,0,2,2),
    ('DBT','L'): (360,18,10,1,2,3), ('DBT','K'): (376,17,11,3,4,5)}
for (m,k), want in expected.items():
    g = [r for r in data if r['F'] == m and r[k] == 'Yes' and r['K'] != r['L']]
    assert summary(g) == want
    print(m, k, summary(g))
for k, want in [('K',(1501,198,158,36,36,61)), ('L',(1723,228,174,39,33,62))]:
    assert summary([r for r in data if r[k] == 'Yes']) == want
assert Counter((r['K'],r['L']) for r in data if r.get('P') == 'Invasive Carcinoma'
               and r['R'] == 'II') == {('Yes','Yes'):69, ('Yes','No'):10, ('No','Yes'):10}
assert sum(r['K'] == 'Yes' and r['B'] == 'Low' and 'P' in r for r in data) == 11
assert sum(r['M'] == 'Yes' for r in data) == 2518
assert sum('Yes' in (r['K'],r['L']) for r in data) == 2586
diff = [r for r in data if (r['M'] == 'Yes') != ('Yes' in (r['K'],r['L']))]
assert all('P' not in r and r['M'] == 'No' for r in diff)
assert Counter(''.join(k for k in 'GHIJ' if r[k] == 'Recall') for r in diff) == {
    'G':64, 'I':1, 'J':2, 'GHIJ':1}

# Post hoc chronological check, assigning the whole boundary date to the late group.
cut = sorted(int(r['E']) for r in data)[len(data)*4//5]
late = [r for r in data if int(r['E']) >= cut]
assert len(late) == 6305
for slot, want in [('G',(59,59,4)), ('H',(81,0,3))]:
    g = [r for r in late if r[slot] == 'Recall' and r['G'] != r['H'] and r['L'] == 'No']
    assert (sum('P' not in r for r in g), sum(r['M'] == 'No' for r in g),
            sum('P' in r for r in g)) == want
    assert all(r['M'] == 'Yes' for r in g if 'P' in r)
ten = [r for r in data if r['C'] == '10']
assert Counter(r['B'] for r in ten) == {'Intermediate':2553, 'Elevated':1035}
assert sum(r['B'] == 'Elevated' for r in data) == 1035
assert sum(r['O'] == 'Yes' and r['B'] == 'Intermediate' for r in ten) == 40
assert sum('Y' not in r for r in ten) == 2
assert max(float(r['Y']) for r in ten if r['B'] == 'Intermediate' and 'Y' in r) < min(
    float(r['Y']) for r in ten if r['B'] == 'Elevated' and 'Y' in r)
print('Global recall differences', len(diff), 'score 10', len(ten))
