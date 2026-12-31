"""Screen simple JATS group headers for count and percentage discrepancies."""
from itertools import groupby
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

def text(node):
    # Keep a footnote marker from changing e.g. 541 into 5411.
    def parts(el):
        yield el.text or ''
        for child in el:
            if child.tag not in ('sup','xref'):
                yield from parts(child)
            yield child.tail or ''
    return ' '.join(''.join(parts(node)).split())

def cells(row):
    if any(c.get('colspan','1') != '1' or c.get('rowspan','1') != '1' for c in row):
        return []
    return list(map(text,row))

def check(ident, path):
    x = ET.parse(path)
    for k, wrap in enumerate(x.findall('.//table-wrap'),1):
        headers = wrap.findall('./table/thead/tr')
        if len(headers) != 1:
            continue
        h = cells(headers[0])
        for i, label in enumerate(h[1:],1):
            m = re.findall(r'\bn\s*=\s*(\d{1,3}(?:,\d{3})+|\d+)(?![\d.]|,\d)',label,re.I)
            if len(m) != 1:
                continue
            n = int(m[0].replace(',',''))
            if not n:
                continue
            for row in wrap.findall('./table/tbody/tr'):
                vals = cells(row)
                if len(vals) != len(h):
                    continue
                entry = re.fullmatch(r'(\d{1,3}(?:,\d{3})+|\d+)\s*\(\s*(\d+(?:\.\d+)?)\s*(%?)\s*\)',vals[i])
                if not entry:
                    continue
                count, pct, sign = entry.groups()
                a = int(count.replace(',',''))
                unit = 10**len(pct.partition('.')[2])
                b = int(pct.replace('.',''))
                if b > 100*unit:
                    continue
                err = abs(100*a*unit-n*b)
                flag = 'over' if a>n else 'large' if err>=5*n*unit else 'small' if 2*err>n else 'ok'
                yield (ident,k,i,flag,sign,vals[0],label,vals[i],n,a,b,unit)

def main():
    ids = Path(__file__).with_name('bib25.ids').read_text().splitlines()
    rows = [r for p in ids for r in check(p,Path(sys.argv[1])/(p+'.xml'))]
    for mode in ('all','explicit'):
        sample = [r for r in rows if mode=='all' or r[4]]
        for kind in ['any','over','large','small','ok']:
            subset = [r for r in sample if kind=='any' or r[3]==kind]
            print(mode,kind,len(subset),len({r[:2] for r in subset}),len({r[0] for r in subset}))
    for k,group in groupby(rows,lambda r:r[:3]):
        vals = list(group)
        bad = [v for v in vals if v[3] in ('large','over')]
        if bad:
            print(*k,len(bad),len(vals),bad[0][6][:45],[(v[5][:24],v[7]) for v in bad[:3]])

def paired(a,b,n=282):
    from fractions import Fraction
    from math import comb
    # Enumerate all pairings consistent with two marginal event counts.
    ps = []
    for both in range(max(0,a+b-n),min(a,b)+1):
        d = a+b-2*both
        tail = sum(comb(d,k) for k in range(min(a,b)-both+1))
        ps.append(min(Fraction(1),Fraction(2*tail,2**d)))
    chi = 2*n*(a-b)**2/((a+b)*(2*n-a-b))
    print('Pearson',chi,'paired range',float(min(ps)),float(max(ps)))
    assert max(ps) < Fraction(1,20)

if __name__=='__main__':
    main()
    paired(56,33)
    paired(18,7)
