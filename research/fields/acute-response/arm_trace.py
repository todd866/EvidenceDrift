"""Metapsy depression-psyctr, ODC-By. See ARM_TRACE.md for sources and limits."""
import csv, hashlib, io, math, subprocess
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import pymupdf

def fetch(url, digest):
    raw = (subprocess.check_output(["curl","-fsSL","--max-time","60",url]) if url.endswith(".pdf")
           else urlopen(url, timeout=60).read())
    assert hashlib.sha256(raw).hexdigest() == digest, url
    return raw

base = 'https://raw.githubusercontent.com/metapsy-project/data-depression-psyctr/'
def pair(r, k):
    return tuple(r[k+'_arm'+j] for j in '12')
def num(x):
    return float(x.replace(',', '.'))
def find(rows, study, instrument):
    r, = [r for r in rows if r['study']==study and r['instrument']==instrument]
    return r

for tag in ['20.0.1','22.0.0','22.0.2','24.0.0','24.0.1','24.0.2']:
    digest = ('a86ceac7d1bbb9079d024576487a5888958b5188ae37f55fffc71aad25a6a7bb' if tag<'24'
              else '5ff7fd7b82ca57c85a9fb78164be8430bef4d5f5a2a70961582344f6278670c4' if tag<'24.0.2'
              else '4695dcf3fb9e8852411ac53aedf592d697743b9bc081569abbe59eefd587d98d')
    rows=list(csv.DictReader(io.StringIO(fetch(base+tag+'/data.csv',digest).decode()),delimiter=';'))
    sc=find(rows,'Scogin, 2018','hscl-d')
    assert 'integrated telehealth' in sc['full_ref'].lower() and sc['year']=='2014'
    assert pair(sc,'n')==('70','64')
    assert [tuple(map(num,pair(sc,k))) for k in ['baseline_m','baseline_sd','mean','sd']]==[
        (16.54,18.48),(11.55,10.46),(11.73,16.06),(9.14,12.32)]
    if tag>='24':
        assert pair(sc,'rand')==('22','18')
        no=find(rows,'Noone, 2022','phq-9')
        assert pair(no,'n')==('10','19') and pair(no,'rand')==('10','10')
    print(tag,len(rows),digest[:12])

assert len(rows)==900
seen=set()
hits=set()
for key in ['n','n_change','totaln']:
    eligible=[(i,j) for i,r in enumerate(rows) for j in '12'
              if all(r[k+'_arm'+j].isdigit() for k in [key,'rand'])]
    bad=[(i,j) for i,j in eligible if int(rows[i][key+'_arm'+j])>int(rows[i]['rand_arm'+j])]
    seen.update(i for i,j in eligible)
    hits.update(i for i,j in bad)
    print(key,len(eligible),len(bad),len(set(i for i,j in bad)))
print('distinct rows screened, flagged, flagged labels',len(seen),len(hits),len({rows[i]['study'] for i in hits}))
print(sorted({rows[i]['study'] for i in hits}))

def report(pmc,digest):
    name='PMC'+pmc+'.1'
    xml=ET.fromstring(fetch('https://pmc-oa-opendata.s3.amazonaws.com/'+name+'/'+name+'.xml',digest))
    return ' '.join(' '.join(xml.itertext()).split())

old=report('4416221','4e05db0ff337072cde9a760816d4d9431c3c165792ee1f25fb70cfadd3a9e299')
new=report('6437761','e7cc9bb1bb17726a33fd2daca54e6183ed20eb3627e9327c95ab0d7bc63ba4d5')
assert '16.54 ± 11.55 18.48 ± 10.46 Time 2 11.73 ± 9.14 16.06 ± 12.32' in old
assert '70 participants assigned to the CBT' in old and '64 participants assigned to the MSC' in old
assert 'Total 22 18' in new and 'HAM-D' in new and '11.73 ± 9.14' not in new
a=report('3780629','744b2afea1730ca4ca503ae91074d2a449bd85260bd99d2333c5b7f31165b409')
b=report('3543408','b08a84df2c93b005548c2c5ab1fd989aa58f0307b7ecdf6175407283f75ddef3')
assert 'n = 38' in a and 'n = 31' in a and '141 randomised to GSH-CBT and 140 to TAU' in b
assert '21.1 (13.3)' in b and '24.0 (11.9)' in b
for suffix,counts in [('a',('141','140')),('b',('38','31'))]:
    group=[r for r in rows if r['study']=='Williams, 2013'+suffix]
    assert group and all(pair(r,'rand')==counts for r in group)
assert pair(find(rows,'Williams, 2013b','bdi-2'),'n')==('141','140')

pdf=fetch('https://discovery.ucl.ac.uk/10153449/1/Stott_noone%20et%20al.%20.pdf',
          '85e5fd744a7fb4d643a04f2b1806fbe2dd6b71775cf8a506ff5ca5ad32549763')
with pymupdf.open(stream=pdf,filetype='pdf') as doc:
    text=' '.join(' '.join(p.get_text() for p in doc).split())
assert '(n=10) or TAU (n=10)' in text and '11.40 (5.21) 11.49 (4.67)' in text
assert pair(no,'mean')==('11,4','11,49') and pair(no,'sd')==('5,21','4,67')

def calc(r,n,m):
    a,b=map(num,pair(r,'mean'))
    s,t=map(num,pair(r,'sd'))
    d=(b-a)/math.sqrt(((n-1)*s*s+(m-1)*t*t)/(n+m-2))
    return d*(1-3/(4*(n+m)-9)),math.sqrt(1/n+1/m+d*d/(2*(n+m)))
for r in [sc,no]:
    g,se=calc(r,*map(int,pair(r,'n')))
    print(r['study'],g,se)
    assert abs(g-num(r['.g']))<1e-12 and abs(se-num(r['.g_se']))<1e-12
g2,se2=calc(no,10,10)
print('10 per arm, g, SE, stored / revised precision',g2,se2,(se2/se)**2)
