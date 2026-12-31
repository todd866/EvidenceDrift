"""Exact integer-denominator audit on directly labelled, unspanned JATS columns."""
from collections import Counter
from pathlib import Path
import json
import re
import sys
import xml.etree.ElementTree as ET

HEADER=re.compile(r'\b[nN]\s*=\s*(\d[\d,]*)(?![\d.])')
CELL=re.compile(r'(\d[\d,]*)\s*\(\s*(\d+(?:\.\d+)?)\s*(%?)\s*\)')


def text(x):
    return ' '.join(''.join(x.itertext()).split())


def interval(count,shown,cap,slack=1):
    """Closed interval in units of half a final place. Admit either tie convention."""
    digits=len(shown.partition('.')[2])
    scale=10**digits
    tick=int(shown.replace('.',''))
    if not 0<=tick<=100*scale or count<0 or cap<1 or slack<0:
        raise ValueError('out of range')
    num=200*scale*count
    low,high=2*tick-slack,2*tick+slack
    if high==0 and num:
        return None
    first=max(1,count,(num+high-1)//high if high else 1)
    last=min(cap,num//low if low>0 else cap)
    return (first,last) if first<=last else None


def screen(doc):
    for t,tab in enumerate(doc.findall('.//table-wrap'),1):
        rows=tab.findall('.//tr')
        if not rows or any(c.get(a,'1')!='1' for c in rows[0] for a in ('rowspan','colspan')):
            continue
        for j,head in enumerate(rows[0]):
            matches=HEADER.findall(text(head))
            if j==0 or len(matches)!=1:
                continue
            cap=int(matches[0].replace(',',''))
            if not cap:
                continue
            values=[]
            for i,row in enumerate(rows[1:],2):
                if len(row)!=len(rows[0]) or any(c.get(a,'1')!='1' for c in row for a in ('rowspan','colspan')):
                    continue
                m=CELL.fullmatch(text(row[j]))
                if not m:
                    continue
                count=int(m[1].replace(',',''))
                if float(m[2])>100:
                    continue
                span=interval(count,m[2],cap)
                status=('fixed' if span and span[1]==cap else 'smaller' if span else
                        'last_place' if interval(count,m[2],cap,2) else 'outside')
                values.append((t,i,j,text(head),text(row[0]),count,m[2],cap,status,bool(m[3])))
            # Require at least three distinct positive counts agreeing with the header.
            if len({r[5] for r in values if r[8]=='fixed' and r[5]})>=3:
                yield from values


def run(folder):
    ids=json.loads((folder/'lineage-review/frozen.json').read_text())
    if len(ids)!=116 or len(set(ids))!=116:
        raise ValueError('frame')
    for key in ids:
        file=sorted(folder.glob(key+'.*xml'))[-1]
        doc=ET.parse(file)
        if key.removeprefix('PMC') not in [text(x).removeprefix('PMC') for x in doc.iter('article-id')]:
            raise ValueError(key)
        for row in screen(doc):
            yield key,row


if __name__=='__main__':
    rows=list(run(Path(sys.argv[1])))
    print(len(set(k for k,r in rows)),len(rows),Counter(r[8] for k,r in rows))
    for key,r in rows:
        if r[8]=='outside':
            print(key,*r[:3],r[3][:19],r[4][:24],*r[5:8],r[9])


def assess(key,r):
    """Reviewed exclusions for the frozen source set. No general error classifier."""
    _,_,_,_,label,c,p,n,state,_=r
    if state!='outside':
        return state
    if key=='PMC11651369' and p.endswith('0') and interval(c,p[:-1],n,2):
        return 'coarser'
    if re.search('median|^Mean |^N \\(missing\\)',label,re.I):
        return 'other statistic'
    if key=='PMC13874045' and label=='n (%)' and (interval(c,p,2519) or (0,0))[1]==2519:
        return 'whole cohort'
    if key=='PMC13199829' and interval(c,p,291)==(291,291):
        return 'possible row share'
    if key=='PMC12779261' and (interval(c,p,4184) or (0,0))[1]==4184:
        return 'possible row share'
    return 'review'


def summary(folder):
    rows=list(run(folder))
    print(Counter(assess(k,r) for k,r in rows))
    return Counter(k for k,r in rows if assess(k,r)=='review')
