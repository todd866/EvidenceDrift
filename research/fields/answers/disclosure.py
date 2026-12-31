"""Reconstruct three designs. No participant records or patient-level linkage."""
from pathlib import Path
from hashlib import sha256
from itertools import product
import xml.etree.ElementTree as ET
import sys

def article(name,digest):
    raw=(Path(sys.argv[1])/name).read_bytes()
    assert sha256(raw).hexdigest()==digest
    return ET.fromstring(raw)
trial=article('trial.xml','374d40b991fb4a460b194ea244894bc93669d1e0767ffcf8a54bfe80649cde68')
uk=article('uk.xml','ba24b25c25307bbb76390d68f5d994d77b4d6182d246cda952eb473970c6e773')
def text(node):
    return ' '.join(''.join(node.itertext()).split())
def depression(table):
    rows=[[text(c) for c in tr] for tr in trial.find(f".//table-wrap[@id='{table}']").iter('tr')]
    row,=[r for r in rows if r[0]=='Depression']
    return [round(float(s)*10) for s in row[-6:]]

# All, three privacy conditions, two incentive levels. Tables 1,2,4,5.
assigned=[324,109,109,106,161,163]
returned=[196,61,69,66,85,111]
for tab,counts in [('T1',assigned),('T2',returned)]:
    head=text(trial.find(f".//table-wrap[@id='{tab}']"))[:390]
    assert all(f'= {n}' in head for n in counts)
def candidates(n,t):
    return [k for k in range(n+1) if abs(2000*k-2*t*n)<=n]
# Assume complete forms are scored, incomplete forms may or may not be.
def options(n,complete,positive):
    return [(d,k) for c in candidates(n,complete) for d in range(c,n+1) for k in candidates(d,positive)]
opts=[options(*v) for v in zip(returned,depression('T4'),depression('T5'))]
joint=[r for r in product(*opts) if all(r[0][j]==sum(s[j] for s in r[1:4])==sum(s[j] for s in r[4:]) for j in (0,1))]
print('joint feasible tables',joint)
print('marginal options',opts)
assert not joint
# Relax completeness entirely, allowing even a single scorable response.
# For any joint table each partition must sum to the same (scored,positive).
def possible(n,t):
    return {(d,k) for d in range(1,n+1) for k in candidates(d,t)}
def totals(groups):
    return {(sum(d for d,k in v),sum(k for d,k in v)) for v in product(*groups)}
def check(values):
    pools=[possible(n,t) for n,t in zip(returned,values)]
    overall=pools[0]
    privacy=totals(pools[1:4])
    incentive=totals(pools[4:])
    return overall & privacy,overall & incentive,privacy & incentive,overall & privacy & incentive

assert check([500]*6)[3]
assert not check([500,500,500,500,100,100])[3]
for tr in trial.find(".//table-wrap[@id='T5']").iter('tr'):
    name,*fields=[text(c) for c in tr]
    if len(fields)!=6 or not fields[0] or not fields[0][0].isdigit():
        continue
    values=[round(float(s.rstrip('*'))*10) for s in fields]
    print(name,*(max(v,default=None) for v in check(values)))
assert not check(depression('T5'))[3]

# UK Table 2. Check both denominator reconstructions.
tab=text(uk.findall('.//body//table-wrap')[1])
assert all(v in tab for v in ['5 (1.7)15 (4.8)','52 (18.1)69 (22.9)','Missing data24','Missing data813'])
for cases,missing in [([5,15],[2,4]),([52,69],[8,13])]:
    print('identifiable anonymous %',[round(100*k/(n-m),2) for k,n,m in zip(cases,[296,315],missing)])

# US Table 2. Both, mandatory only, research only, neither.
overall=[102,94,104,2174]
guard=[44,30,27,598]
active=[58,64,77,1576]
assert overall==[a+b for a,b in zip(guard,active)]
for both,clinical,research,neither in (overall,guard,active):
    n=both+clinical+research+neither
    print(n,'clinical research net pp discordant% positive overlap% positive agreement%',
          *(round(100*x,2) for x in [(both+clinical)/n,(both+research)/n,(research-clinical)/n,
            (clinical+research)/n,both/(both+clinical+research),2*both/(2*both+clinical+research)]))
