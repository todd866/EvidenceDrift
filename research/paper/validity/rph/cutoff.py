"""Sharp subset risk differences conditional on the size of the excluded group."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import sys
from xml.etree import ElementTree
from star_age import reconstruct


def retained(n,y,k):
    if not all(type(v) is int for v in (n,y,k)) or not (0<=y<=n and 0<=k<n):
        raise ValueError((n,y,k))
    return Fraction(max(y-k,0),n-k), Fraction(min(y,n-k),n-k)


def interval(left,right,k,l):
    a,b = retained(*left,k)
    c,d = retained(*right,l)
    return a-d,b-c


def threshold(left,right):
    return next((k for k in range(min(left[0],right[0]))
                 if interval(left,right,k,k)[0]<0),None)


def verify(root):
    import pymupdf
    def checked(name,digest):
        data=(root/name).read_bytes()
        if sha256(data).hexdigest()!=digest:
            raise ValueError(name)
        return data
    xml=checked('isar.xml','3af669dcd1a1ac2844cc8497ceffe48164f9bb68d5e9c45bed05764ee5db339b')
    [section]=[s for s in ElementTree.fromstring(xml).iter('sec')
               if 'STAR trial' in ''.join(s.itertext())]
    rows=[''.join(p.itertext()) for p in section.iter('p')]
    j=rows.index('PGT-A is recommended for')
    if rows[j+1]!='Advanced maternal age (36–40 years)' or not any(
        'STAR trial' in r and '35–40' in r for r in rows[:j]):
        raise ValueError('ISAR scope')
    pdf=checked('nicepg.pdf','82ea1a532c9c464318055dd780ad2608d016d583a9e8e5fd9804f47549eb451b')
    with pymupdf.open(stream=pdf,filetype='pdf') as doc:
        reference=' '.join(doc[9].get_text().split())
        rationale=' '.join(doc[14].get_text().split())
        if ('Munn' not in reference or '2019' not in reference or
            'not sustained in the intention to treat analysis' not in rationale or
            'insufficient evidence that PGT-A was effective in older women' not in rationale):
            raise ValueError('NICE rationale')


if __name__=='__main__':
    verify(Path(sys.argv[1]))
    for itt in (True,False):
        pair=[(a.total,y) if itt else (a.selected,a.events) for a,y in reconstruct()[0]]
        k=threshold(*pair)
        print(itt,pair,k, [tuple(map(float,interval(*pair,i,i))) for i in (k-1,k,25)])
