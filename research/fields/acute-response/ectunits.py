"""Read the journal recommendation grades and the source review's event counts."""
from collections import Counter
import re
import sys
import xml.etree.ElementTree as ET


def clean(c):
    return ' '.join(''.join(c.itertext()).split())


def grades(tree):
    rows = {}
    for row in tree.findall('.//tr'):
        cells = [clean(c) for c in row]
        if len(cells) < 3 or not re.fullmatch('R[0-9]+', cells[-3]):
            continue
        key = int(cells[-3][1:])
        assert key not in rows
        grade = cells[-1].rstrip('.')
        rows[key] = (grade.split('⊕')[0], grade.count('⊕') or None)
    assert set(rows) == set(range(1, 45))
    print(Counter(rows.values()))
    print('Strong, low or very low', [i for i, (s, q) in rows.items()
                                      if s == 'Strong' and q in (1, 2)])


def events(tree):
    table = tree.find('.//table-wrap[@id="Tab4"]')
    rows = [[clean(c) for c in r] for r in table.findall('.//tr')]
    for start, stop, people in [(3, 10, 169), (14, 21, 148)]:
        total = int(rows[stop][3])
        assert f'{total}/{people}' in rows[stop+1][3]
        counts = [int(r[3].split()[0]) for r in rows[start:stop]]
        assert sum(counts) == total
        for row, count in zip(rows[start:stop], counts):
            print(row[0][:26], row[3], 'share of events', round(100*count/total, 2),
                  'events per 100 records', round(100*count/people, 2))


if __name__ == '__main__':
    grades(ET.parse(sys.argv[1]))
    events(ET.parse(sys.argv[2]))
