"""PROMDEP published aggregate results only. Optional pinned XML path."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from sys import argv
from urllib.request import urlopen
from xml.etree import ElementTree as ET

raw=Path(argv[1]).read_bytes() if len(argv)>1 else urlopen(
    'https://pmc-oa-opendata.s3.amazonaws.com/PMC11221421.1/PMC11221421.1.xml',timeout=30).read()
assert sha256(raw).hexdigest()=='04434010be9f6a904688a6227d747492938c975c135fa3d90badfdfbaa0e1bc2'
body=' '.join(''.join(ET.fromstring(raw).find('body').itertext()).split())
for token in ['259 (85.8%)','201 controls','106 in the intervention arm','18 in the control arm',
              '174 (67.2%)','112 (55.7%)','71 (67.0%)','102/183','90 out of 259','68 out of 201',
              '48 (45.3%)','57/183']:
    assert token in body, token

def points(*x):return [round(float(a)*100,4) for a in x]
def calc(title,i,c,im,cu):
    # i,c total events by arm. im and cu are the selected diagonal.
    iu,cm=i-im,c-cu
    a,b,d,e=F(im,106),F(iu,153),F(cm,18),F(cu,183)
    arm=F(i,259)-F(c,201)
    diag=a-e
    mix=F(im+cm,124)-F(iu+cu,336)
    within=F(259,460)*(a-b)+F(201,460)*(d-e)
    assert diag==arm+F(153,259)*(a-b)+F(18,201)*(d-e)
    print(title,'counts',im,iu,cm,cu,'rates',points(a,b,d,e))
    print('arm, diagonal, crude monitored, within I/C, standardised',points(arm,diag,mix,a-b,d-e,within))
    print('decompose diagonal',points(arm,F(153,259)*(a-b),F(18,201)*(d-e)))
    print('full arm difference limits',points(F(i,302)-F(c+26,227),F(i+43,302)-F(c,227)))
    flips=[(y,x) for x in range(44) for y in range(27) if F(i+x,302)<=F(c+y,227)]
    print('minimum missing control events to erase arm advantage, intervention missing events',
          min(flips) if flips else None)
    return a-b,d-e
assert max(calc('prescription',174,112,71,102))<0
assert min(calc('contacts',90,68,48,57))>0

def mechanism(label,im,iu,cm,cu):
    # Replicate proportions on a common integer scale, not patient counts.
    always,never = 18*259,153*201
    switch = 259*201-always-never
    fixed_m,fixed_u = cm*259,iu*201
    low,high = cu*259-fixed_u,im*201-fixed_m
    assert 0<=fixed_m<=always and 0<=fixed_u<=never
    assert 0<=low<=high<=switch
    assert F(high-low,switch)==(F(im+iu,259)-F(cm+cu,201))/(F(106,259)-F(18,201))
    # For switchers, outcomes indexed by (rest of package, score).
    for k in (0,low,high,switch):
        y={(0,0):low,(0,1):high if k==low else low,(1,0):k,(1,1):high}
        for z,expected in [(0,(cm*259,cu*259)),(1,(im*201,iu*201))]:
            assert (fixed_m+z*y[z,z], fixed_u+(1-z)*y[z,z])==expected
    print(label,'switcher mass, usual and package events',switch,low,high)
    print('Wald ratio and score-only range within package (pp)',
          points(F(high-low,switch),F(high-switch,switch),F(high,switch)))

mechanism('prescription',71,103,10,102)
mechanism('contacts',48,42,11,57)
