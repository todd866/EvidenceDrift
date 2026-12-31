"""Compare printed PReDicT economic estimates under a common-input assumption."""
from decimal import Decimal as D
from io import BytesIO
from hashlib import sha256
from pathlib import Path
import re
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile


def raw(path, digest):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == digest
    return data


def cells(row, tag):
    return [' '.join(''.join(c.itertext()).split()) for c in row.findall(tag)]


def number(s):
    s = s.replace('−', '-').replace('€', '').replace(',', '').replace(' ', '')
    return D(re.match(r'-?\d+(?:\.\d+)?', s)[0])


def audit(root):
    article = ET.fromstring(raw(root/'aic/PMC13107311.xml',
        '2709c0ac37adc009555fbb565f9335525c9c6e5d5998e156246fad3bd95bda6b'))
    with ZipFile(BytesIO(raw(root/'econ.docx',
            '2e23073656206e46cdb9e84b45aca5cea0845c561bb644d4ddc752cd4fb8e884'))) as z:
        tabs = ET.fromstring(z.read('word/document.xml')).findall('.//{*}tbl')

    def table(i):
        return [cells(r,'./{*}tc') for r in tabs[i].findall('./{*}tr')]

    main = [cells(r,'td') for r in article.findall(".//table-wrap[@id='tbl4']//tr")]
    def estimates(rows, start):
        return [[number(x) for x in row[start:start+3]] for row in rows
                if row and row[0].startswith('HRQoL')]
    def benefits(i):
        return [(number(r[1]),number(r[3])) for r in table(i) if r[0].startswith(('I:', 'II:', 'III:'))]
    uk = [(number(r[8]),number(r[10])) for r in table(14) if r[0]=='HRQoL']
    print('sample,perspective,cost,qaly,icer,threshold,reported,implied,rounding_compatible,sign_flip')
    for group, data, nmb in [('all',estimates(main,2),benefits(13)),
                             ('UK',estimates(table(14),1),uk),
                             ('employed',estimates(table(23),2),benefits(24))]:
        assert len(data)==len(nmb)==3, (group,data,nmb)
        # A common effect implies one NMB shift across perspectives.
        shifts = [hi-lo for lo,hi in nmb]
        assert (max(shifts)-min(shifts)>2) == (group != "employed"), shifts
        for perspective,(cost,q,icer),pair in zip(('health','combined','society'),data,nmb):
            # Is the printed ratio possible after rounding each input?
            c, h, i = D('.005'), D('.00005'), D('.5')
            products = [a*b for a in (q-h,q+h) for b in (icer-i,icer+i)]
            assert min(products)<=cost+c and max(products)>=cost-c,(cost,q,icer)
            for w, reported in zip((34000,50000),pair):
                implied = w*q-cost
                err = w*h+c
                ok = abs(implied-reported)<=err+i
                flip = (implied+err<0<reported-i or reported+i<0<implied-err)
                print(group,perspective,cost,q,icer,w,reported,implied,ok,flip,sep=',')


if __name__=='__main__':
    audit(Path(sys.argv[1]))
