"""Reconcile Table 2 by estimate, keeping signs, threshold units and exclusions visible."""
from decimal import Decimal as D
from hashlib import sha256
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=='0ef6f71fb9879d54241ce32e34672cd47c43ecda5604540ddf176529cd967c08'
def text(c):
    return ''.join(''.join(c.itertext()).split()).replace('−','-').replace(',','')
def num(s):
    return None if s=='NA' else D(s)
data={}
for tr in ET.fromstring(raw).find(".//table-wrap[@id='Tab2']").findall('.//tr')[2:]:
    row=[text(c) for c in tr]
    if '[' in row[0]:
        ref=int(row.pop(0).split('[')[1].split(']')[0])
        assert len(row)==12
    if len(row)==12:
        th=num(row.pop())
    idx=int(row.pop(0))
    assert idx==len(data)+1
    if idx==73:
        assert row[-1]=='NO' and len(row)==9
        row[-1:]=[None,None]  # one NO for two possible fields
    assert len(row)==10
    cost,q,local,euro,cost2,q2,local2,euro2=map(num,row[:8])
    data[idx]=(ref,th,q,q2,local,local2,euro,euro2,row[8],row[9])
assert len(data)==92 and len({r[0] for r in data.values()})==53
def describe(ids):
    return len(ids),len({data[i][0] for i in ids}),ids
for flag in ['YES','YESc','NO',None]:
    print('conclusions',flag,describe([i for i,r in data.items() if r[-1]==flag])[:2])
print('quadrant yes',sum(r[-2]=='YES' for r in data.values()))
print('no threshold',describe([i for i,r in data.items() if r[1] is None]))
for k in [4,6]:
    eligible=[]; gains=[]; losses=[]
    for i,r in data.items():
        ref,th,q,q2=r[:4]
        if th is None or q is None or q2 is None:continue
        assert q and q2
        # Sign of incremental net monetary benefit = sign of Q * (T - ICUR).
        ok=q*(th-r[k])>0
        ok2=q2*(th-r[k+1])>0
        eligible.append(i)
        if ok!=ok2:
            (losses if ok else gains).append(i)
    print('scale',k,'eligible',describe(eligible)[:2],'gain',describe(gains),'loss',describe(losses))
    print('positive effects only',describe([i for i in eligible if min(data[i][2:4])>0])[:2])
    print('positive changes',[(i,data[i][0]) for i in gains+losses if min(data[i][2:4])>0])
