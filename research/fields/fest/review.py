"""Verify the Lean transcription against the pinned PMC version of Table 1."""
from pathlib import Path
import hashlib
import re
import sys
import xml.etree.ElementTree as ET

URL = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC11116935.1/PMC11116935.1.xml'
SHA = '86ded95b7d8e87a4a29284bb26c1457e38649a317b72ef511e5d73a14ef58ccb'


def extract(raw):
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError("Source changed. Review table layout and version before recoding.")
    table = ET.fromstring(raw).find('.//table-wrap')
    rows = {}
    for tr in table.findall('.//tr')[1:]:
        c = [' '.join(''.join(a.itertext()).split()) for a in tr]
        name = c[0].split()[0].rstrip(',').replace('-', '')
        study_label = name + re.search(r'(?:19|20)([0-9]{2})', c[0])[1]
        if study_label in rows or len(c) != 12:
            raise ValueError(c[0])
        n, women = re.search(r'(\d+)\((\d+)\)', c[1]).groups()
        mode = 'assumed' if c[9] == 'Assumed' else 'varied' if c[9].startswith('External raters') else 'other'
        # The Ogrodniczuk XML joins outcomes to the preceding cell.
        outcome = c[9] if study_label == 'Ogrodniczuk99' else c[10]
        rows[study_label] = (n, women, mode, str(outcome.count('*')))
    return rows


def check(raw):
    body = Path(__file__).with_name('Real.lean').read_text().split('namespace Review2024')[1]
    entries = re.findall(r'⟨"([^"]+)", (\d+), (\d+), \.(\w+), (\d+)⟩', body)
    actual = extract(raw)
    expected = {k: tuple(v) for k, *v in entries}
    if len(entries) != 21 or expected != actual:
        raise ValueError((expected.items() ^ actual.items()))
    print('21 rows match by study, sample size, women, exposure coding and significance marks')


if __name__ == '__main__':
    check(Path(sys.argv[1]).read_bytes())
