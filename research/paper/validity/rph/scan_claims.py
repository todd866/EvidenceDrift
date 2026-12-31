"""Audit linked 2x2 tables, test attainability and downstream citation roles."""
from fractions import Fraction
from pathlib import Path
from hashlib import sha256
import csv
import sys
import xml.etree.ElementTree as ET
from rescan import Screen, fisher

DOI='10.3390/ijerph192114311'
# Manually classified citation uses. Each anchor must be in the same paragraph
# as a direct bibliographic link to the source DOI.
EDGES=[
    ('12734339','conclusion repeated','repeat head CT in mild TBI patients'),
    ('12296501','need for guidance','guidance related to the need for repeating CT'),
    ('13644175','risk attribution','antithrombotic therapy'),
    ('13644175','risk attribution','SDH thickness greater than 5 mm'),
]


def text(node):
    return ' '.join(''.join(node.itertext()).split())


def edge(root, anchor):
    ids={ref.get('id') for ref in root.findall('.//ref') if DOI in text(ref).lower()}
    if len(ids)!=1 or None in ids:
        raise ValueError('ambiguous or absent source link')
    hits=[p for p in root.findall('.//body//p') if anchor in text(p)
          and any(ids.intersection(x.get('rid','').split()) for x in p.findall('.//xref'))]
    if len(hits)!=1:
        raise ValueError('citation context changed')
    return sha256(text(hits[0]).encode()).hexdigest()


def counts(tab):
    rows=[[int(text(c).split()[0]) for c in tr[1:]] for tr in tab.findall('.//tbody/tr')]
    if len(rows)!=3 or any(len(row)!=3 for row in rows):
        raise ValueError('expected 2 by 2 with totals')
    return rows


def residuals(rows):
    return tuple(a+b-total for a,b,total in rows),tuple(a+b-total for a,b,total in zip(*rows))


def exact(n,m,k):
    if min(n,m)<=0 or not 0<=k<=n+m:
        raise ValueError('invalid margins')
    return {j:fisher(Screen(n,n,j),Screen(m,m,k-j),False)
            for j in range(max(0,k-m),min(k,n)+1)}


def graph(folder):
    for pmc,role,anchor in EDGES:
        ref=ET.parse(folder/f'PMC{pmc}.1.xml')
        yield [f'PMC{pmc}', DOI, role, anchor, edge(ref,anchor)]


def audit(folder):
    from scipy.stats import chi2_contingency
    source=folder/'PMC9658041.1.xml'
    if sha256(source.read_bytes()).hexdigest()!='10f221c4c26a3d45bb51b96e7f1680432d2dca86832f87fed2a98cd322f05cdd':
        raise ValueError('review source revision')
    r=ET.parse(source)
    for anchor in ('none of the patients without neurological deterioration required',
                   'patient showed no neurological deterioration','only one patient on long-term aspirin',
                   'Chi-square test with Yate','p < 0.005'):
        if not any(anchor in text(p) for p in r.findall('.//body//p')):
            raise ValueError(anchor)
    tabs=list(map(counts,r.findall('.//table-wrap')[2:6]))
    for i,rows in enumerate(tabs,3):
        a,b,total=rows
        cells=[a[:2],b[:2]]
        values=[chi2_contingency(cells)[1],chi2_contingency(cells,correction=False)[1],
                float(exact(sum(cells[0]),sum(cells[1]),a[0]+b[0])[a[0]])]
        matches=[name for name,p in zip(('Yates','Pearson','Fisher'),values)
                 if round(p,2)==[.18,.73,1.,.97][i-3]]
        if matches!=[['Fisher'],['Pearson'],['Yates','Fisher'],['Yates']][i-3]:
            raise ValueError('test compatibility changed')
        print('scan table',i,rows,residuals(rows),matches,values)
    a,b,_=tabs[0]
    for alpha in (Fraction(1,20),Fraction(1,200)):
        k=next(k for k in range(1,190) if min(exact(a[2],b[2],k).values())<alpha)
        print('scan first attainable',alpha,k)
    with Path(__file__).with_suffix('.csv').open(newline='') as f:
        manifest=list(csv.reader(f))
    if list(graph(folder))!=manifest[1:]:
        raise ValueError('citing passage changed')
    print('scan edges verified',len(manifest)-1)


if __name__=='__main__':
    audit(Path(sys.argv[1]))
