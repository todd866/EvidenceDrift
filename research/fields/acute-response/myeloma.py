"""Audit PMC13443862.1 using the article XML and both supplements, in order."""
from hashlib import sha256
from pathlib import Path
from sys import argv
from xml.etree import ElementTree as E
from zipfile import ZipFile


def tables(f):
    x = E.fromstring(ZipFile(f).read('word/document.xml'))
    return [[[''.join(e.text or '' for e in c.findall('.//{*}t'))
              for c in r.findall('{*}tc')] for r in t.findall('{*}tr')]
            for t in x.findall('.//{*}tbl')]


xml, first, second = map(Path, argv[1:])
assert [sha256(f.read_bytes()).hexdigest() for f in (xml, first, second)] == [
    '226132aca29c235f1f5bd2b5ad669913d8428f034ab5829ad34dee0e7b0e8a43',
    '2dab4d0f4d5d3fd603808ff106b6c429fe318c1911ea5865a86b55fdf20171de',
    '360c1515a5bfb585c74b7b1269cc55916eaef48ff1344309a0cd7ca242cf94bd']
article = E.parse(xml)
abstract = ''.join(article.find('.//abstract').itertext())
assert '30 newly diagnosed patients with MM and 30 healthy controls' in abstract
assert '0.711 for SLCO4A1-AS1 (cut-off: 0.805-fold; sensitivity: 80%; specificity: 100%)' in abstract
for ref, pmid in [('CR17', '32687454'), ('CR21', '31127025')]:
    assert article.findtext(f".//ref[@id='{ref}']//pub-id[@pub-id-type='pmid']") == pmid
    assert article.find(f".//body//xref[@rid='{ref}']") is not None

data = tables(first)
assert data == tables(second)
assert [s.strip() for s in data[1][4]] == ['ROC of LncRNA SLCO4A1-AS1', 'Area', '0.711']
t = data[2]
assert t[0][2:7:2] == ['Sensitivity%', 'Specificity%', 'Youden index']
assert t[4][0] == 'LncRNA SLCO4A1-AS1'
assert [(r[1], r[2], r[4], r[6]) for r in t[4:7]] == [
    ('< 0.805', '80', '60', '40'), ('< 0.295', '50', '86.67', '36.67'),
    ('< 0.415', '56.67', '80', '36.67')]
assert t[4][5] == '42.32% to 75.41%'
assert 24 * 30 * 10000 > 7115 * 900
print('Minimum wins from abstract: 720/900. Table 3 implies 12/30 false positives.')

# Synthetic ordering by increasing expression. No participant measurements.
order = 'DDDDDCDDDDDDDCDCDCDCDCDCDCDCDCDCDCDDCCDCCCCCCCCCCCCCCCCDDDDD'
assert order.count('D') == order.count('C') == 30
path = [(order[:i].count('D'), order[:i].count('C')) for i in range(61)]
assert all(point in path for point in [(15, 4), (17, 6), (24, 12)])
assert max(tp - fp for tp, fp in path) == 12
wins = sum(order[i+1:].count('C') for i, v in enumerate(order) if v == 'D')
assert wins == 640 and round(wins / 900, 3) == 0.711
print('Synthetic ranks fit all three Table 3 points and AUC', wins / 900)
