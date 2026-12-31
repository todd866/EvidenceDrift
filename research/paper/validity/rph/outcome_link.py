"""Compare the numerical signature of a forest plot with every compatible outcome row."""
from dataclasses import dataclass
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

from locking import odds

# Figure 5 of PMC7359611 and rs.2.18595/v2, visually transcribed.
# Locked events/total, unlocked events/total. Keep raw counts for all identities.
RCT = [(3,29,2,30), (11,90,7,87), (35,130,7,136)]
OTHER = [(3,44,0,74), (1,56,1,51), (3,18,5,29)]


@dataclass(frozen=True)
class Signature:
    k: int
    n: int
    m: int
    estimate: float
    low: float
    high: float
    p: float
    i2: int


@dataclass(frozen=True)
class Block:
    outcome: str
    stratum: str
    printed_n: int
    events: tuple[int,int]
    signature: Signature


def reconstruct(studies):
    # Add half to all four cells of a single-zero table, only during estimation.
    adjusted = []
    for a,n,b,m in studies:
        if not (0 <= a <= n and 0 <= b <= m and n*m) or a+b in (0,n+m):
            raise ValueError("invalid or uninformative row")
        adjusted.append((a+.5,n+1,b+.5,m+1) if min(a,n-a,b,m-b)==0 else (a,n,b,m))
    d,lo,hi,q,_,p = odds(adjusted)
    k=len(studies)
    n,m=sum(x[1] for x in studies),sum(x[3] for x in studies)
    return Signature(k,n,m,round(d,2),round(lo,2),round(hi,2),round(p,2),
                     round(max(0,100*(q-k+1)/q)) if q else 0)


def text(node):
    return ' '.join(''.join(node.itertext()).split())


def read_tables(root):
    for table in root.findall('.//table-wrap')[2:4]:
        section=None
        for row in table.findall('.//tbody/tr'):
            cells=list(map(text,row))
            if len(cells)==1:
                section=cells[0]
                continue
            label,k,N,left,right,het,estimate=cells
            if label not in ('RCT subgroup','Non-RCT subgroup','Overall'):
                section=label
                label='Overall'
            if 'N/A' in (left,right,het,estimate):
                continue
            a,n=map(int,left.split('/'))
            b,m=map(int,right.split('/'))
            vals=re.findall(r'-?[0-9]+(?:\.[0-9]+)?',estimate.replace('−','-'))
            if len(vals)!=4:
                raise ValueError(estimate)
            i2=int(re.search(r'=\s*(\d+)%',het)[1])
            yield Block(section,label,int(N),(a,b),Signature(int(k),n,m,*map(float,vals),i2))


def candidates(blocks, signature):
    # A signature match is a lead. Report all ties and test event counts separately.
    return [b for b in blocks if b.signature==signature]


def require(value, msg):
    if not value:
        raise ValueError(msg)


def audit(folder):
    root=ET.parse(folder/'PMC7359611.1.xml')
    require(any('Comparison of mortality' in text(f) for f in root.findall('.//fig')), 'caption')
    blocks=list(read_tables(root))
    for group,rows in [('RCT subgroup',RCT),('Non-RCT subgroup',OTHER),('Overall',RCT+OTHER)]:
        sig=reconstruct(rows)
        found=candidates(blocks,sig)
        require([(b.outcome,b.stratum) for b in found]==[('Thigh pain',group)],'match changed')
        counts=(sum(x[0] for x in rows),sum(x[2] for x in rows))
        require(counts==(found[0].events if group!='Overall' else (56,22)),'events')
        print("identity",group,sig,counts,found[0].events)
    death=next(b for b in blocks if b.outcome=='Mortality')
    require(death.signature==Signature(4,388,326,1.30,.94,1.82,.12,0),'mortality')
    require(death.events==(71,49),'mortality counts')
    mismatches=[(b.outcome,b.stratum,b.printed_n,b.signature.n+b.signature.m)
                for b in blocks if b.printed_n!=b.signature.n+b.signature.m]
    print('identity screened',len(blocks),'inconsistent N',mismatches)
    rows=RCT+OTHER
    omit=[reconstruct(rows[:i]+rows[i+1:]) for i in range(len(rows))]
    print('identity omit in plot order',[(s.estimate,s.low,s.high,s.p) for s in omit])
    require(sum(s.low<=1<=s.high for s in omit)==4,'sensitivity changed')
    other=ET.parse(folder/'PMC7407850.1.xml')
    require(any('Caiaffa' in text(row) and '26.9% LG vs. 5% UG' in text(row)
                and 'thigh pain' in text(row) for row in other.findall('.//tr')), 'external check')


if __name__=='__main__':
    audit(Path(sys.argv[1]))
