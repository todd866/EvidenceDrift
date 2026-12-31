"""Trace selected review flags to three original XML tables. No person-level records."""
from decimal import Decimal as D
from hashlib import sha256
from urllib.request import urlopen
from xml.etree import ElementTree as E

def source(i,sha):
    data=urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{i}.1/PMC{i}.1.xml',timeout=30).read()
    assert sha256(data).hexdigest()==sha
    return E.fromstring(data)
def rows(t,k):
    return [[' '.join(''.join(c.itertext()).split()).replace('−','-').replace(',','') for c in r]
            for r in t.findall(f".//table-wrap[@id='{k}']//tbody/tr")]
def number(cell):
    return D(cell.replace("- ", "-").split()[0])
def named(table,name):
    match,=[r for r in table if r[0]==name]
    return match
review=rows(source(7510122,'0ef6f71fb9879d54241ce32e34672cd47c43ecda5604540ddf176529cd967c08'),'Tab2')
def flag(i):
    r=review[i-1]
    j=r.index(str(i))
    assert r[j+10]=='YES'
    return tuple(number(c) for c in [r[j+1],r[j+2],r[j+5],r[j+6]])
stroke=source(4696099,'9f872cf4cf1b97ebbee07282746c15b45164d9ba14d96d6aa75826253c06ae26')
subtotal=next(r for r in rows(stroke,'Tab2') if r[0]=='Subtotal')
raw=number(subtotal[3])-number(subtotal[5])
s=rows(stroke,'Tab4')
h,q=[number(r[1]) for r in s if r[0]=='Healthcare perspective']
assert raw==D('-1284.0') and h==-q and q==D('1281.4')
assert [number(r[1]) for r in s[:3]]==[number(r[1]) for r in s[4:7]]
a,b,c,d=flag(85)
assert round(q)==a and round(number(s[4][1]))==c
print('stroke raw, HADS, QALY, net at either sign, societal',raw,h,q,40000*b-h,40000*b-q,40000*d-number(s[4][1]))
family=source(3849827,'76322398942169fd50958a4c59753edcba23f89d4adc03db42ce1b75fce66f5a')
t=rows(family,'T3')
dyad=number(named(t,'Total patient- caregiver dyad')[5])
a,b,c,d=flag(36)
assert dyad==c and dyad-number(named(t,'Informal care')[5])-number(named(t,'Absenteeism')[5])==a
adj=named(rows(family,'T4'),'ITT Adjusted')
assert number(adj[3])==d and number(adj[5])==c
print('dyad QALY printed and implied by ratio',d,c/number(adj[7]))
online=source(3057305,'9d365b097ef2eeccc99719b0e6afade11bc65566f1c8da77c042cf48bda23b18')
t=rows(online,'table3')
for k in (89,90):
    a,b,c,d=flag(k)
    direct,total=[next(r for r in t if r[0].startswith(x)) for x in ('Sum of direct medical','Total costs')]
    direct_gap=number(direct[k-88])-number(direct[3])
    assert number(total[k-88])-number(total[3])==c
    print(k,'direct medical vs review, societal',direct_gap,a,c)
    assert direct_gap>30000*b>c and a>30000*b
