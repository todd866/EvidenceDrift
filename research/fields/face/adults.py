"""Reweight reported score frequencies. No reconstruction of individual skulls."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile


def text(x):
    return ' '.join(''.join(x.itertext()).split())


def read(path):
    with ZipFile(path/'extra.docx') as source:
        doc = ET.fromstring(source.read('word/document.xml'))
    tabs = doc.findall('.//{*}tbl')
    article = ET.parse(path/'12532765.xml')
    main = article.findall('.//table-wrap')[0].findall('.//tr')
    totals = [[int(text(r[k])) for r in main[3:9]] for k in (1,2)]
    result = {}
    for sex,t in enumerate(tabs[2:4]):
        rows = [[text(c) for c in r.findall('{*}tc')] for r in t.findall('{*}tr')]
        assert rows[2][2:8]==['20-29','30-39','40-49','50-59','60-69','70-79']
        for trait in ['Gla','Or']:
            i, = [j for j,r in enumerate(rows) if r[0]==trait]
            assert [r[0] for r in rows[i+1:i+6]]==list('12345')
            for dec in range(6):
                col = 3+2*dec
                scores = tuple(int(r[col]) for r in rows[i+1:i+6])
                assert sum(scores)==int(re.search(r'\d+',rows[i][dec+2])[0])
                assert sum(scores)<=totals[sex][dec]
                result[trait,sex,dec] = scores
    return totals,result


def high(scores,k):
    return F(sum(scores[k-1:]),sum(scores))


def mix(pair,p):
    return (1-p)*pair[0]+p*pair[1]


def threshold(young,ref):
    if young[0]==young[1]:
        return 'all' if young[0]>ref else 'none'
    assert young[0]<young[1]
    return (ref-young[0])/(young[1]-young[0])


def ordinal(young,ref,p,q):
    # Probability of the higher grade, giving half credit to a tie.
    def share(group,w,i):
        return mix([F(x[i],sum(x)) for x in group],w)
    return sum(share(young,p,i)*share(ref,q,j)*F(1 if i==j else 2,2)
               for i in range(5) for j in range(i+1))


def draw(n,p):
    return [comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]


def compare(n,p,q):
    a,b = draw(n,float(p)),draw(n,float(q))
    return sum(x*sum(b[:i]) for i,x in enumerate(a)),sum(x*y for x,y in zip(a,b))


def main(path):
    totals,data = read(path)
    for trait in ['Gla','Or']:
        bins = [[tuple(x+y for x,y in zip(data[trait,s,d],data[trait,s,d+1]))
                 for s in (0,1)] for d in (0,2,4)]
        print(trait,'age, high/observed and missing (women then men)')
        for i,b in enumerate(bins):
            print(20+i*20,[(sum(x[3:]),sum(x),sum(totals[s][2*i:2*i+2])-sum(x))
                            for s,x in enumerate(b)])
        for p,q in [(F(1,2),F(1,2)),(F(3,4),F(1,2)),(F(1),F(1))]:
            print('ordinal, young and comparison male shares',str(p),str(q),
                  *(round(float(ordinal(bins[0],b,p,q)),4) for b in bins[1:]))
        for k in [2,3,4,5]:
            pairs = [[high(x,k) for x in b] for b in bins]
            y = pairs[0]
            print('cut',k,'young male share for parity vs middle, older (half male)',
                  *(str(threshold(y,mix(b,F(1,2)))) for b in pairs[1:]))
            if k!=4:
                continue
            for p in (F(1,2),F(3,4),F(1)):
                print('young share',str(p),'high % young, middle, older',
                      *(round(100*float(mix(b,p if i==0 else F(1,2))),2)
                        for i,b in enumerate(pairs)))
            p,q = mix(y,F(3,4)),mix(pairs[1],F(1,2))
            for n in (10,30,100):
                print('n, fraction young higher, tied',n,*(round(x,4) for x in compare(n,p,q)))
            for age in [1,2]:
                def limits(i,s):
                    b = bins[i][s]
                    n = sum(totals[s][2*i:2*i+2])
                    return F(sum(b[3:]),n),F(n-sum(b[:3]),n)
                def ends(i,w):
                    return [mix(pair,w) for pair in zip(limits(i,0),limits(i,1))]
                a,b = ends(0,F(3,4)),ends(age,F(1,2))
                print('missing bounds, difference pp',age,
                      round(float(100*(a[0]-b[1])),3),round(float(100*(a[1]-b[0])),3))


if __name__=='__main__':
    main(Path(sys.argv[1]))
