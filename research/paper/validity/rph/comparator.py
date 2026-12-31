"""Audit a binary-outcome synthesis, separating comparator and design decisions."""
from dataclasses import dataclass
import csv
import hashlib
from math import exp, log, sqrt
from pathlib import Path
import sys
import urllib.request
import xml.etree.ElementTree as ET
from septum import tables, check

XML = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC11298444.1/PMC11298444.1.xml'
SHA = 'e9cef945db9169979649e113ca722508e4d2c03fc09dc3f6a69525681e7dc3c8'


@dataclass(frozen=True)
class Study:
    ref: int
    randomized: bool
    arms: tuple
    counts: tuple


def eligible(studies, target, randomized=False):
    return [s for s in studies if s.arms == target and (not randomized or s.randomized)]


def pool(studies):
    """RevMan-style MH-centred Q, DL variance, inverse variance random effects."""
    if not studies:
        raise ValueError('no eligible comparison')
    rows = [s.counts for s in studies]
    if not all(0 < a <= n and 0 < b <= m for a,n,b,m in rows):
        raise ValueError('requires positive counts in both arms')
    y = [log(a*m/(b*n)) for a,n,b,m in rows]
    var = [1/a-1/n+1/b-1/m for a,n,b,m in rows]
    if min(var) <= 0:
        raise ValueError('zero variance')
    w = [1/v for v in var]
    centre = log(sum(a*m/(n+m) for a,n,b,m in rows) /
                 sum(b*n/(n+m) for a,n,b,m in rows))
    q = sum(t*(r-centre)**2 for t,r in zip(w,y))
    tau2 = (max(0,(q-len(rows)+1)/(sum(w)-sum(t*t for t in w)/sum(w)))
            if len(rows)>1 else 0)
    weights = [1/(v+tau2) for v in var]
    p = [t/sum(weights) for t in weights]
    mu = sum(t*r for t,r in zip(p,y))
    margin = 1.96/sqrt(sum(weights))
    return exp(mu), exp(mu-margin), exp(mu+margin), q, tau2, p


def audit(root):
    path = root/'septmeta.xml'
    raw = path.read_bytes() if path.exists() else urllib.request.urlopen(XML,timeout=45).read()
    check(hashlib.sha256(raw).hexdigest()==SHA,'review changed')
    doc = ET.fromstring(raw)
    rows = [[''.join(c.itertext()).strip() for c in row]
            for row in doc.find('.//table-wrap').iter('tr')][1:]
    check('16600229' in ''.join(doc.findall('.//ref')[15].itertext()),'reference changed')
    itt, pp = tables(root)
    target = ('uterine incision','expectant')
    # Manual extraction from publisher PDF p5, live birth panel. Actual arms
    # adjudicated from reference 16 abstract and 17/18 methods.
    studies = [Study(16,True,('uterine + cervical incision','uterine incision'),(13,15,11,13)),
               Study(17,False,target,(32,151,36,106)),
               Study(18,True,target,(12,36,12,33))]
    check(studies[-1].counts==pp['Live birth'],'PP mismatch')
    check(sum(int(row[5]) for row in rows)==468,'headline total')
    for row,s in zip(rows,studies,strict=True):
        check(f'({s.ref})' in row[0] and tuple(map(int,row[7:9]))==s.counts[1::2],
              'table and plot arms differ')
    direct = eligible(studies,target)
    trial = eligible(studies,target,True)
    return [('published',studies),('same_comparator_PP',direct),('randomized_PP',trial),
            ('same_comparator_ITT',[direct[0],Study(18,True,target,itt['Live birth'])]),
            ('randomized_ITT',[Study(18,True,target,itt['Live birth'])])]


if __name__ == '__main__':
    out = csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('scenario refs n rr lower upper Q tau_squared weights_percent'.split())
    for label,group in audit(Path(sys.argv[1])):
        *stats,p = pool(group)
        out.writerow([label,'|'.join(str(s.ref) for s in group),
                      sum(sum(s.counts[1::2]) for s in group),
                      *(round(x,6) for x in stats),'|'.join(f'{100*t:.1f}' for t in p)])
