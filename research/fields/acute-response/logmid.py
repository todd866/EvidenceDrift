"""Audit NICE NG222 B4 against Evidence Review B tables 15,16,30,31. Optional B4, B files."""
from collections import Counter
from hashlib import sha256
from io import BytesIO
from fractions import Fraction as F
from math import log,exp
from pathlib import Path
from subprocess import check_output
from sys import argv
import re
import pymupdf
from openpyxl import load_workbook

def get(i,url,digest):
    raw=Path(argv[i]).read_bytes() if len(argv)>i else check_output(['curl','-fsSL',url])
    assert sha256(raw).hexdigest()==digest
    return raw
w=load_workbook(BytesIO(get(1,'https://www.nice.org.uk/guidance/ng222/evidence/b4-pairwise-and-nma-comparisons-for-review-questions-2.12.2-excel-400716158874',
    'e6db4f27dd5ebd54e5fa7339d517df31efae44f65266ce536d50391063c483c3')),read_only=True,data_only=True)
d=pymupdf.open(stream=get(2,'https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415',
    'fa6e79e6cd27d9f854745ff1f11d2bd23cde0919c1eea2b1ddfc239a30c469c3'),filetype='pdf')
def page(j):return ' '.join(d[j-1].get_text().split())
number=r'-?\d+(?:\.\d+)?'
def nums(s):return tuple(map(float,re.findall(number,s)))
def table(s):
    return Counter(nums(v) for v in re.findall(number+r' \[[^\]]+\] '+number+r' \[[^\]]+\]',s))
total=Counter()
for sh,j,t in [(w['Less severe'],47,15),(w['More severe'],126,30)]:
    assert 'logOR ±0.25' in page(j-1)
    first,second=(page(j)+' '+page(j+1)).split(f'Table {t+1}.',1)
    observed=[table(s.split('Abbreviations:')[0]) for s in (first,second)]
    replay=[Counter(),Counter()]
    c=Counter()
    for i,r in enumerate(sh.values,1):
        if i==1:continue
        a,l,h=nums(r[3])
        v,p,q=nums(r[4])
        assert l<=a<=h and p<=v<=q and abs(v-a-r[5])<1e-8
        out=not l<=v<=h
        if r[2]=='SMD':
            old=new=abs(v-a)>=.5-1e-9
        else:
            assert min(a,v)>.005 and min(l,h,p,q)>=0,r
            A,V=F(str(a)),F(str(v))
            old=abs(A-V)>=F(128,100)
            new=abs(log(v/a))>=.25
            rev=abs(1/A-1/V)>=F(128,100)
            assert max(A/V,V/A)==max((1/A)/(1/V),(1/V)/(1/A))
            if old!=rev:print("inversion",sh.title,i,r[:3],a,v)
            assert new==(abs(log(a/v))>=.25)
            small,big=sorted((a,v))
            robust=(big-.005)/(small+.005)>=exp(.25)
            possible=(big+.005)/(small-.005)>=exp(.25)
            c.update(binary=1,raw=old,logged=new,reverse_changes=old!=rev,
                     robust=robust,possible=possible,add=new and not old,drop=old and not new)
            if old!=new:print(sh.title,i,r[0],r[1],r[2],a,v,'add' if new else 'drop',out)
        if old:replay[int(not out)][(a,l,h,v,p,q)]+=1
        c.update(all=1,printed=old,logrule=new,printed_out=old and out,log_out=new and out)
    assert observed[0]+observed[1]==replay[0]+replay[1]
    assert sum(observed[0].values())==(11 if j==47 else 17)
    assert observed[0]-replay[0]==(Counter() if j==47 else Counter({(-.2,-1.01,.6,.47,-1.78,2.88):1}))
    for x,y in zip(observed,replay):
        print('table',sum(x.values()),'unmatched printed',x-y,'unmatched workbook',y-x)
    print(sh.title,c)
    total.update(c)
print(total)
assert total['all']==253 and total['binary']==113
assert total['raw']==18 and total['logged']==52 and total['reverse_changes']==23
assert 'SSRIs 159 2.74' in page(33) and 'Pill placebo 303 2.55' in page(33)
assert round(exp(2.74-2.55),2)==1.21
assert 'Exercise individual + AD 40' in page(95)
assert 'Exercise individual + AD 40 -1.13 (-2.21 to -0.09)' in page(98)
assert 'Exercise individual + AD 40 -0.96 (-2.25 to 0.27)' in page(116)
assert 'summary of the differences between the pairwise analysis and the NMA' in page(160)
for j in [89,128,132]:
    print('exercise',j,list(w['More severe'].values)[j-1])
