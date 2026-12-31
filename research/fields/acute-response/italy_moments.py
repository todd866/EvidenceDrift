"""Necessary consistency checks on all seven shared continuous variables."""
from fractions import Fraction as F
from math import sqrt
from hashlib import sha256
from xml.etree import ElementTree as ET
import sys,re
from pathlib import Path
from italy_paths import clean,fetch

raw=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else fetch('PMC6536685')
assert sha256(raw).hexdigest()=='3eb58de8d34f665c85ee33fcff4c759d47d44032bafe3d7a625cfa2524c067c1'
r=ET.fromstring(raw)
def rows(i):return [[clean(c) for c in tr] for tr in r.findall(f'.//table-wrap[@id="T{i}"]//tr')]
def interval(s):
    radius=F(1,20) if '.' in s else F(1,2)
    return (F(s)-radius,F(s)+radius)
def parse(s):
    a,b=re.fullmatch(r'([0-9.]+) \(([0-9.]+)\)',s).groups()
    return interval(a),interval(b)
def pooled(x,y,n,m):
    (a,b),(s,t)=parse(x)
    (c,d),(u,v)=parse(y)
    N=n+m
    means=((n*a+m*c)/N,(n*b+m*d)/N)
    gap=(max(0,a-d,c-b),max(abs(a-d),abs(b-c)))
    def var(i,j,z,ddof):return ((n-ddof)*i*i+(m-ddof)*j*j+F(n*m,N)*z*z)/(N-ddof)
    # Enclose both sample and population SD conventions.
    return means,(min(var(s,u,gap[0],k) for k in (0,1)),max(var(t,v,gap[1],k) for k in (0,1)))
def clash(a,b,c):return max(a[0],b[0],c[0])>min(a[1],b[1],c[1])
a,b=rows(1),rows(3)
flags=[]
for i,j in [(2,3),(11,5),(12,6),(13,7),(14,8),(15,9),(17,10)]:
    label=a[i][0].split(',')[0]
    assert label==b[j][0].split(',')[0]
    mean,sd=parse(a[i][1])
    x,v=pooled(*a[i][2:4],165,129)
    y,w=pooled(*b[j][1:3],84,210)
    flag=clash(mean,x,y),clash(tuple(z*z for z in sd),v,w)
    flags.append(flag)
    print(label,flag,[tuple(round(float(z),3) for z in p) for p in (mean,x,y)],
          [tuple(round(sqrt(z),3) for z in p) for p in (v,w)])
assert flags==[(False,False),(True,True),(False,False),(True,False),
              (False,False),(False,False),(True,True)]
