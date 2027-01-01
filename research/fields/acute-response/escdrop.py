"""Reconstruction of Yin et al., Table 1, Figure 2 and supplement S12/S13."""
from contextlib import redirect_stdout
from io import StringIO
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import sys

with redirect_stdout(StringIO()):
    from esc4111 import raw, all_resp, fixed, pool, short

def pin(local,path,digest):
    url='https://pmc-oa-opendata.s3.amazonaws.com/'+path
    buf=(Path(sys.argv[1])/local).read_bytes() if sys.argv[1:] else urlopen(url,timeout=45).read()
    assert sha256(buf).hexdigest()==digest
    return buf

doc=pin('yin.doc','PMC10675869.1/12888_2023_5382_MOESM1_ESM.doc',
        'b682ffa83a149772128c3ece9541ba9b6bc472c02e38195a29faff87c27f4839')
assert doc.count(b'\x89PNG')==14

def flat(t):
    return ' '.join(''.join(t.itertext()).split())
xml=ET.fromstring(raw)
table=[[flat(c) for c in r] for r in xml.iter('tr')]
assert table[0][-1].startswith('Overall discontinuation')
assert len(table)==31
arms={}
for name,a,n,b,m in all_resp:
    prefix='SCT-MD-02' if name=='SCT' else name
    r,=[r for r in table[1:] if r[0].startswith(prefix)]
    assert r[2]==f'{n}/{m}'
    x,u,y,v=map(int,r[-1].split('/'))
    if (u,v)!=(n,m):
        assert (name,y,v,m)==('Kasper',47,182,164)
    if name=='Ou':
        assert '(83/115)' in r[8] and '(87/117)' in r[8]
        assert (n-a,m-b)==(83,87)
    arms[name]=(5*x>u)+(5*y>v)
    print(name,r[-1],arms[name])
assert len(arms)==14

# Manually read every S12/S13 row. Only Ou differs in counts from Figure 2.
for limit,names,ou,totals,printed in [
    (2,'Colonna Lepola Moore Ou Yevtushenko Kasper Mao',(56,64,57,64),
     (355,943,441,950),(.81,.68,.97,18.62)),
    (1,'Lepola Moore Ou Yevtushenko',(56,115,57,117),
     (160,522,224,540),(.71,.51,.98,10.40))]:
    subset=[r for r in all_resp if r[0] in names.split()]
    published=[('Ou',*ou) if r[0]=='Ou' else r for r in subset]
    assert tuple(sum(r[i] for r in published) for i in range(1,5))==totals
    stats=pool(published)
    assert short((*stats[:3],stats[4]),2)==printed
    replay=[r for r in all_resp if arms[r[0]]<limit]
    assert set(names.split()) < {r[0] for r in replay}
    extra=[r for r in replay if r not in subset]
    assert [r[0] for r in extra]==(['Baldwin','Alexopoulos','Ventura'] if limit==2 else ['Mao','Baldwin','Ventura'])
    for label,data in [('printed',published),('Ou restored',subset),('add only',published+extra),
                       ('rule',replay),('omit Kasper',[r for r in replay if r[0]!='Kasper'])]:
        print(limit,label,len(data),sum(r[2]+r[4] for r in data),short(pool(data)[:4],5),short(fixed(data),5))
    assert pool(published)[2]<1 and pool(subset)[2]<1
    assert pool(replay)[2]>1

# The clinical review's claims and the comparator outcomes in its cited sources.
later=ET.fromstring(pin('escforward/PMC13720856.1.xml','PMC13720856.1/PMC13720856.1.xml',
                        'f360e973c1161bf7f32156a9ba06993c21e3bff4c603aafce3a69b02450454b7'))
for no,phrase,idpart in [(30,'lower discontinuation rates attributable to adverse events','05382-8'),
                         (32,'lower discontinuation rates than fluoxetine, paroxetine, citalopram, and fluvoxamine','CD006532')]:
    rid=f'b{no}-pcp-36-4-451'
    assert idpart in flat(later.find(f".//ref[@id='{rid}']"))
    assert any(phrase in flat(p) and any(x.get('rid')==rid for x in p.iter('xref')) for p in later.iter('p'))
assert '0.97, 95% CI 0.93 to 1.01' in flat(xml)
old=ET.fromstring(pin('PMC4164382.1','PMC4164382.1/PMC4164382.1.xml',
                      '80e84d1b5985efb0e456ebce686d653ae8fdd788b521323ef9cc1768ad7d954e'))
for n in (7,9):
    t,=[t for t in old.iter('table-wrap') if flat(t).startswith(f'Comparison {n}Failure')]
    ssri={flat(r[0]).split()[-1]:flat(r[4]) for r in t.iter('tr') if len(r)==5 and flat(r[0]).startswith('1.')}
    assert set(ssri)=={'Citalopram','Fluoxetine','Paroxetine','Sertraline'}
    print(n,ssri)
