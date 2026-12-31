"""Replay the private anthropology audit. Optional argument is a directory of source files."""
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import field

here = Path(__file__).resolve().parent
ecology = here / 'ecology'


def table(path, index):
    t = ET.parse(path).findall('.//table-wrap')[index]
    return [[' '.join(''.join(cell.itertext()).split()) for cell in row] for row in t.iter('tr')]


def sources(root):
    for line in (here / 'anthropology.tsv').read_text().splitlines():
        name, digest, _ = line.split('\t')
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name
    data = table(root / 'gene.xml', 0)
    recorded = field.rows(here / 'diversity')
    assert len(recorded) == 18
    for j in range(1, 7):
        for i in range(3, 6):
            row = recorded[(j - 1) * 3 + i - 3]
            assert row['who'] == data[0][j]
            assert row['total'] == data[1][j].replace(',', '')
            assert [row['cases'], row['percent']] == re.findall(r'[0-9.]+', data[i][j].replace(',', ''))
    assert data[7][1:] == ['0.001274','0.001273','0.001266','0.001275','0.001263','0.001291']
    east = table(root / '0189390.xml', 1)
    assert [r[1:] for r in east[1:]] == [
        ['46.7%', '46.7%', '6.7%', '—', '15'],
        ['38.9%', '44.4%', '11.1%', '5.6%', '18'],
        ['41.7%', '50.0%', '8.3%', '—', '12']]
    west = ' '.join(''.join(ET.parse(root / '0220464.xml').getroot().itertext()).split())
    assert '60.0% of the males (n = 8)' in west and '68.8% (n = 18)' in west
    print('Source hashes, Table 1 percentages and heterozygosity, eastern grades and western text checked')


if __name__ == '__main__':
    if len(sys.argv) > 1:
        sources(Path(sys.argv[1]))
    for name, expected in [('diversity', set()), ('ear-canal', {'westMale', 'eastCited'})]:
        results = field.check(here / name, write=False)
        assert {k for k, ok in results.items() if not ok} == expected
        print(name, len(results), 'checked')
    output = subprocess.check_output([sys.executable, ecology / 'coast_check.py'], text=True)
    assert output == (ecology / 'pp13b.txt').read_text()
    for proof in ('Coast.lean', 'Crossing.lean'):
        field.lean(ecology, str(ecology), proof)
        print(proof, 'checked')
