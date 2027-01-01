"""Locate Brown 2021 citations in a fixed public XML subset. No automatic verdicts."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

PAPERS = """10008156 10020686 10373337 10466165 10471722 10557560 10579678
10646202 10650510 10694210 10705916 10940463 11004433 11230560 11291508
11330128 11410971 11504941 11510210 11573214 11586475 11776425 11861194
11889294 11985483 12147673 12179039 12197409 12250597 12271174 12283817
12346134 12550661 12628126 12652156 12678040 12829046 12972557 12998146
13043487 13065803 13197248 13294852 13326875 13443295 13447951 13580881
13630195 8635695 8872607 9011941 9320748 9692859 9797985 9798606 9815009
9829627 9851381 9983845""".split()


def clean(node):
    return ' '.join(''.join(node.itertext()).split()).replace('−', '-').replace('–', '-')


def check(folder):
    linked = total = 0
    hits = []
    for i in PAPERS:
        t = ET.parse(folder / f'PMC{i}.xml')
        ref, = [r for r in t.findall('.//ref')
                if re.search('33580709|CD013560', clean(r), re.I) or
                ('2021' in clean(r) and 'antidepressant treatment for postnatal depression' in clean(r).lower())]
        key = ref.attrib['id']
        body = t.find('.//body')
        marks = [x for x in body.findall('.//xref') if key in x.get('rid', '').split()]
        if i in ('12550661', '11985483'):
            assert clean(ref).startswith('43 ' if i == '12550661' else '352 ')
            assert 'brown' in clean(ref).lower() and marks
        if i == '12550661':
            row, = [r for r in body.findall('.//tr') if clean(r).startswith('R20')]
            assert clean(row[-1]) == 'Strong⊕⊕◯◯'
        for x in marks:
            x.text = '@@'
        s = clean(body)
        assert s.count('@@') == len(marks)
        linked += bool(marks)
        total += len(marks)
        for match in re.finditer('@@', s):
            window = s[max(0, match.start()-240):match.end()+240]
            if re.search(r'\bsevere\b|moderate.to.severe', window, re.I):
                hits.append(i)
                print('PMC'+i, key, match.start())
    print('records, linked, pointers, windows', len(PAPERS), linked, total, len(hits))


if __name__ == '__main__':
    check(Path(sys.argv[1]))
