"""Check Table 4 and decompose documented suppression under two test coverages."""
from fractions import Fraction as F
from urllib.request import urlopen
from xml.etree import ElementTree as ET

URL='https://pmc-oa-opendata.s3.amazonaws.com/PMC7749539.1/PMC7749539.1.xml'


def split(active,control):
    def rates(row):
        s,t,n=row
        if not 0<=s<=t<=n or not t:
            raise ValueError('invalid nested counts')
        return F(t,n),F(s,t)
    x,p=rates(active)
    y,q=rates(control)
    return x*p-y*q,p-q,(x-y)*(p+q)/2,(p-q)*(x+y)/2,x*p-y*q-(1-y),x*p-y*q+(1-x)


def verify():
    with urlopen(URL,timeout=30) as r:
        tree=ET.parse(r)
    table=next(t for t in tree.iter('table-wrap') if t.findtext('label')=='Table 4')
    rows=[[' '.join(''.join(c.itertext()).split()) for c in row] for row in table.iter('tr')]
    for fragment in [['SoC (N = 1173)','Intervention (N = 977)'],
                     ['Viral load completed','999 (85.2%)','887 (90.8%)'],
                     ['Viral load suppressed','969 (82.6%)','853 (87.3%)'],
                     ['969 (97%)','853 (96.2%)']]:
        if not any(row[j:j+len(fragment)]==fragment for row in rows for j in range(len(row))):
            raise ValueError(fragment)
    print([round(100*float(x),4) for x in split((853,887,977),(969,999,1173))])


if __name__=='__main__':
    verify()
