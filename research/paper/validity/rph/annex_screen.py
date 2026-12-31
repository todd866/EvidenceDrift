"""Screen absolute effects in WHO infertility evidence tables, retaining unmatched rows."""
import csv
import re
import sys
from pathlib import Path
from who_version import pages
from fractions import Fraction as F
import hashlib
import urllib.request

DOCS = {
'A': ('9fcecf81-e877-435b-9440-6ad30c518bfb','75430251d00a0219357c6776741b8eca20e83af0b7b35aff060f9a02534ef69d'),
'B': ('ec0ba5b9-9b96-4ad0-9f26-449e53950008','982fbf5b2f48938e1adc0aef28f44ad5cc0c26016962d7c82fece15d253036c3'),
'C': ('7497763a-f61a-4f6a-b314-1ff40fbda398','facfd99ab83085e16bb568a2d8db786ac1b2fdbec0a29651645ec5294d5c88b7'),
'D': ('0ff8e20c-0f91-4eb0-8869-cd47b0d73ee8','27db17ecdb9fec09565a7ad40873bdc4724ded3cf5c00adc008da407058f9066'),
'E': ('c7ad4588-2367-4ddb-bb7e-9b84d99f771e','1e979000a33f521bc579af53299ec29c78d4d9ad76cbcd075a437b6d9b38da11'),
'F': ('1a5f0efc-cf27-4ebe-b229-dd5c517c9025','d35b85d71e25ee5dcbc776f6e25495da91d0f5d96b7dc74125b593ad037ae9e9')}

RATIO=re.compile(r'\b(OR|RR) (\d+\.\d+)\b')
CI=re.compile(r'\((\d+\.\d+) to .{0,85}?(\d+\.\d+)\)')
POINT=re.compile(r'\b(\d{1,3}) per (?:1,?000 )?(\d+) (more|fewer)\b')
LIMITS=re.compile(r'\((\d+) (more|fewer) to (\d+) (more|fewer)\)')


def fetch(root,letter):
    uid,sha=DOCS[letter]
    name='Eannex' if letter=='E' else letter
    f=root/f'iris{name}.pdf'
    url=f'https://iris.who.int/server/api/core/bitstreams/{uid}/content'
    raw=f.read_bytes() if f.exists() else urllib.request.urlopen(url,timeout=90).read()
    if hashlib.sha256(raw).hexdigest()!=sha:
        raise ValueError('source changed '+letter)
    if not f.exists():
        f.write_bytes(raw)
    return pages(f)


def risk(kind,b,x):
    if kind=='RR':
        return min(1000,b*x)
    if kind=='OR':
        return 1000*b*x/(1000-b+b*x)
    raise ValueError('measure')


def check(kind,base,ratio,observed):
    b,x=F(base),F(ratio)
    half=F(1,2)
    unit=half/10**len(ratio.split('.')[1])
    low=max(0,b-half)
    high=min(1000,b+half)
    # Conservative interval, including unknown precision of the control risk.
    a=risk(kind,low,max(0,x-unit))-high
    z=risk(kind,high,x+unit)-low
    return (round(float(risk(kind,b,x)-b),3), observed+half<a or observed-half>z)


def signed(n,word):
    return int(n)*(1 if word=='more' else -1)


def scan(page):
    page=re.sub(r'(?<=\d),(?=\d{3}\b)', '', page)
    matches=list(RATIO.finditer(page))
    for i,m in enumerate(matches):
        kind,ratio=m.groups()
        span=page[m.end():min(m.end()+275,matches[i+1].start() if i+1<len(matches) else len(page))]
        span=re.split(r'\bRD\b|not estimable|⨁[^⨁]{0,3} - ',span)[0]
        ci=CI.search(span)
        pts=list(POINT.finditer(span)) if ci and '1000' in span else []
        if not pts:
            yield (i+1,kind,'unparsed',ratio,'','','','','')
            continue
        for j,pt in enumerate(pts):
            if j and ('RCT' in span[pts[j-1].end():pt.start()] or 'observational' in span[pts[j-1].end():pt.start()]):
                continue
            base,n,direction=pt.groups()
            end=pts[j+1].start() if j+1<len(pts) else len(span)
            limits=LIMITS.search(span,pt.end(),end)
            checks=[('point',ratio,signed(n,direction))]
            if limits:
                l,ld,h,hd=limits.groups()
                checks.extend([('low',ci[1],signed(l,ld)),('high',ci[2],signed(h,hd))])
            for label,x,observed in checks:
                expected,flag=check(kind,base,x,observed)
                yield (i+1,kind,label,x,base,observed,expected,int(flag),int(base)+observed)


def main(root):
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('annex pdf_page match type component ratio baseline printed computed flag implied'.split())
    for letter in DOCS:
        for i,p in enumerate(fetch(root,letter)):
            for row in scan(p):
                w.writerow([letter,i,*row])


if __name__=='__main__':
    main(Path(sys.argv[1]))
