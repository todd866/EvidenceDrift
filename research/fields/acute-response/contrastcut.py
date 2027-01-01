"""Check the exact Lean graph against response-marked Table 1 rows."""
from pathlib import Path
from hashlib import sha256
import re
import sys
from urllib.request import urlopen
import xml.etree.ElementTree as ET

published = 'https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2026.1962608/xml/nlm'
archive = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC13748327.1/PMC13748327.1.xml'


def graph(xml):
    root = ET.fromstring(xml)
    table = root.find('.//table-wrap')
    result = {}
    for row in table.findall('.//tr'):
        cells = [''.join(c.itertext()).strip() for c in row]
        if '①' in cells[-1]:
            ref = int(re.search(r'\((\d+)\)', cells[0]).group(1))
            if ref in result:
                raise ValueError('duplicate reference')
            result[ref] = tuple(c.removesuffix(' ECT') for c in cells[2:4])
    return result


def check(src, extracted):
    code = src.split('def rows : List (Nat × Tx × Tx) :=')[1].split('def ect')[0]
    triples = re.findall(r'\((\d+), (\w+), (\w+)\)', code)
    if len(triples) != 12 or len(extracted) != 12 or {
            int(i):(a,b) for i,a,b in triples} != extracted:
        raise ValueError('Table 1 differs from Lean input')


if __name__ == '__main__':
    source = Path(__file__).with_name('ContrastCut.lean').read_bytes()
    if sha256(source).hexdigest() != 'ec9fc1a33c0f0c49694779e1b3599521f74bfc941c247bdb98c3b2c223d3ef79':
        raise ValueError('unreviewed Lean revision')
    for item in sys.argv[1:] or [published, archive]:
        xml = urlopen(item,timeout=30).read() if item in (published,archive) else Path(item).read_bytes()
        rows = graph(xml)
        check(source.decode(), rows)
        # A cross-group recoding of reference 49 must fail.
        try:
            check(source.decode(), {**rows,49:('sham','BT')})
        except ValueError:
            pass
        else:
            raise RuntimeError('missed changed comparator')
        print(sha256(xml).hexdigest(), '12 matching rows, changed comparator rejected')
