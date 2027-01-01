"""Brown 2021 PDF pages (pdftotext -layout) against Mishra 2026 PMC XML."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

from leaguecheck import clean

# Brown study key, PDF page, attrition, manually matched primary PMID.
# Hantsoo 2013 cites the 2014 print article. None means no Table 2 match.
BROWN = [
    ('Appleby 1997', 45, 'Unclear', '9099116'),
    ('Bloch 2012', 48, 'Low', '22401479'),
    ('Chibanda 2014', 49, 'Unclear', None),
    ('Hantsoo 2013', 51, 'Unclear', '24173623'),
    ('Kashani 2017', 53, 'High', '27595298'),
    ('Milgrom 2015', 55, 'Unclear', '25586754'),
    ("O'Hara 2019", 57, 'Unclear', '30447565'),
    ('Sharp 2010', 60, 'Unclear', None),
    ('Wisner 2006', 62, 'High', '16855451'),
    ('Wisner 2015', 64, 'Unclear', '26061609'),
    ('Yonkers 2008', 66, 'High', '18363420'),
]


def check_pdf(text):
    pages = text.split('\f')
    for name, page, risk, _ in BROWN:
        body = pages[page - 1]
        assert name + ' (Continued)' in body, name
        assert re.findall(r'Incomplete outcome data\s+(\w+) risk', body) == [risk], name
    print('PDF study and judgement checks', len(BROWN))


def audit(xml):
    tree = ET.parse(xml)

    def rows(key):
        table = tree.find(f'.//table-wrap[@id="{key}"]')
        return [[clean(c) for c in r] for r in table.findall('.//tr')]

    ratings = rows('T2')
    assert ratings[0][4] == 'D3'
    trials = [r for r in rows('T1')[1:] if r[5] == 'Treatment']
    cross = Counter()
    remove = set()
    for name, _, risk, pmid in BROWN:
        if not pmid:
            continue
        ref, = [r for r in tree.findall('.//ref')
                if pmid in [clean(v) for v in r.findall('.//pub-id')]]
        key = '[' + clean(ref.find('label')).strip('.') + ']'
        row, = [r for r in ratings if key in r[1]]
        trial, = [r for r in trials if key in r[1]]
        assert row[1] == trial[1] and name.split()[0] in row[1].replace('’', "'")
        print(name, key, risk, row[4], row[-1], trial[4])
        cross[risk, row[4]] += 1
        if risk == 'High':
            remove.add(trial[1])
    print('crosswalk', cross)
    matrix = rows("d69e7359")
    assert all(matrix[i][j] for i, j in combinations(range(24), 2))
    labels = [r[i] for i, r in enumerate(rows('d69e7359'))]
    assert len(set(labels)) == len(labels) == 24
    lost = set()
    for drug in ('Paroxetine', 'Nortriptyline', 'Saffron', 'Fluoxetine', 'Sertraline', 'Placebo'):
        assert drug in labels
        sources = {r[1] for r in trials if re.search(r'\b' + drug + r'\b', r[4], re.I)}
        print(drug, len(sources), len(sources - remove))
        if sources and not sources - remove:
            lost.add(drug)
    assert lost == {'Paroxetine', 'Nortriptyline'}
    pairs = list(combinations(labels, 2))
    print('pairs involving lost drugs', sum(bool(lost.intersection(p)) for p in pairs), len(pairs))


if __name__ == '__main__':
    if len(sys.argv) > 2:
        check_pdf(Path(sys.argv[2]).read_text())
    audit(sys.argv[1])
