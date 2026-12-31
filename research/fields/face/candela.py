"""Recount the published correlations and marker summaries, CANDELA 2016."""
from itertools import product
from math import sqrt
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
import pymupdf

NAMES = ['Forehead profile','Brow ridge protrusion','Cheekbone protrusion',
         'Nasal root breadth','Nose bridge breadth','Nose wing breadth',
         'Nose profile','Nose protrusion','Nose tip shape','Columella inclination',
         'Upper lip thickness','Lower lip thickness','Chin shape','Chin protrusion']


def take(s,key,n):
    return [float(v) for v in s.split(key,1)[1].split()[:n]]


def partial(r,x,y):
    return (r-x*y)/sqrt((1-x*x)*(1-y*y))


def interval(r,x,y):
    # Enclose the numerator and positive denominator independently.
    def bounds(z):
        return z-.005,z+.005
    def squares(z):
        a,b = bounds(z)
        return (0 if a<=0<=b else min(a*a,b*b)),max(a*a,b*b)
    ab = [a*b for a,b in product(bounds(x),bounds(y))]
    num = r-.005-max(ab),r+.005-min(ab)
    den = [sqrt((1-a)*(1-b)) for a,b in product(squares(x),squares(y))]
    ratios = [a/b for a,b in product(num,den)]
    return min(ratios),max(ratios)


def residual(r,x,y,a,b):
    # Assumes identical rows and nested OLS. a,b are full covariate R-squared.
    wiggle = sqrt((a-x*x)*(b-y*y))
    scale = sqrt((1-a)*(1-b))
    return (r-x*y-wiggle)/scale,(r-x*y+wiggle)/scale


def main(path):
    with pymupdf.open(path/'old.pdf') as doc:
        pages = [' '.join(p.get_text().split()) for p in doc]
        snps = [s['text'] for block in doc[48].get_text('dict')['blocks']
                for line in block.get('lines',[]) for s in line['spans'] if 'rs223537' in s['text']]
        assert snps==['rs2235371']
    assert 'FP BR CB' in pages[35] and 'CS CP Sex' in pages[35]
    sex = take(pages[35],'Sex',14)
    print('Pair, original, sex partial, rounding envelope')
    for i,j in [(0,1),(1,2),(1,12),(1,13),(12,13),(2,13)]:
        r = take(pages[34],NAMES[j],j)[i]
        x,y = sex[i],sex[j]
        print(NAMES[i],NAMES[j],r,round(partial(r,x,y),4),
              tuple(round(z,5) for z in interval(r,x,y)))
        a,b = [take(pages[46],NAMES[t],9)[0]/100 for t in (i,j)]
        print('Same-sample covariate scenario at printed values',
              tuple(round(z,5) for z in residual(r,x,y,a,b)))
    print('Trait, SNP heritability and SE, covariate and extra R2 in %, extra % of residual')
    for i in [0,1,2,12,13]:
        name = NAMES[i]
        h,se = take(pages[36],name,2)
        row = take(pages[46],name,9)
        print(name,h,se,row[0],row[-1],round(100*row[-1]/(100-row[0]),3))
    print('Brow individual increments',take(pages[46],NAMES[1],9)[1:-1])
    print('Brow repeat ratings and inter-rater ICC',take(pages[33],NAMES[1],3))
    for label in ('Age','BMI','African anc.','European anc.','American anc.'):
        print('Brow correlation',label,take(pages[35],label,14)[1])
    p,adj = take(pages[48],NAMES[1],2)
    assert 'IRF6' in pages[48] and len(re.findall(r'rs\d+',pages[48]))==15
    print(snps[0],p,adj,'across 15',round(15*adj,4))
    print('Combined score raw, adjusted',take(pages[51],NAMES[1],2))
    t = ET.parse(path/'4874031.xml')
    table = t.findall('.//table-wrap')[0]
    replicated = [r[1].text for r in table.findall('.//tr')[1:]]
    assert len(replicated)==4 and snps[0] not in replicated
    print('Table 1 replication',replicated)


if __name__=='__main__':
    main(Path(sys.argv[1]))
