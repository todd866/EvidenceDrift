"""Compare posted MADRS and SDS tests in the frozen sds_registry.tsv cohort.
Snapshot SHA256 b469a93d6d256b42bad951dde6734f9f928d1424610f0e7d5d5c9b60492a77aa.
"""
from collections import Counter
from decimal import Decimal as D
import contextlib, csv, io
from hashlib import sha256
with contextlib.redirect_stdout(io.StringIO()) as buf:
    import sds_registry as src
assert sha256(buf.getvalue().encode()).hexdigest()=='04e339e6c548fc21a27c382b793ff1f43c4ac808e20bea9675dffe370be9e9d8'
cohort = {r['nct'] for r in csv.DictReader(io.StringIO(buf.getvalue()),delimiter='\t')}
def tests(o,n):
    names = {g['id']:g['title'] for g in o['groups']}
    vals = o.get('analyses',[])
    if len(o['classes'])>1:
        assert o['classes'][-1]['title']=='SDS Total Score'
        vals = [a for a in vals if 'sds total' in a.get('pValueComment','').lower()]
        assert len(vals)==1
    out = {}
    for a in vals:
        key = tuple(sorted(names[i] for i in a['groupIds']))
        if n=='NCT01034462' and len(key)==1:
            assert key==('Placebo',) and a['paramValue']=='-3.095'
            key=tuple(sorted(names.values()))
        if n=='NCT01727726' and a['groupIds']==['OG000','OG001']:
            assert a['paramValue'] in ('-1.48','-0.23')
            key=tuple(sorted([names['OG000'],names['OG002']]))
        assert len(key)==2 and key not in out
        raw = a['pValue']
        assert raw[0] in '=<0123456789'
        p = D(raw.lstrip('=<'))
        assert not raw.startswith('<') or p < D('.05')
        outside = None
        if 'ciLowerLimit' in a and 'ciUpperLimit' in a:
            if str(a['ciPctValue'])!='95':
                assert str(a['ciPctValue'])=='90' and '0.10' in a['pValueComment']
                out[key]=(p<D('.05'),None,raw)
                continue
            outside = D(a['ciLowerLimit'])*D(a['ciUpperLimit'])>0
        out[key]=(p<D('.05'),outside,raw)
    return out

rows, studies, missing, absent = [], [], [], []
for t in src.result['studies']:
    n=t['protocolSection']['identificationModule']['nctId']
    if n not in cohort: continue
    cohort.remove(n)
    os=t['resultsSection']['outcomeMeasuresModule']['outcomeMeasures']
    m,s=[src.first(os,r) for r in (r'montgomery|madrs',r'sheehan disability|\bSDS\b')]
    a,b=tests(m,n),tests(s,n)
    if not a or not b:
        absent.extend((n,v[0]) for v in a.values())
        missing.append((n,len(a),len(b)))
        continue
    assert a.keys()==b.keys()

    studies.append((n,any(x[0] for x in a.values()),any(x[0] for x in b.values())))
    for k in a:
        same=all(src.counts(m)[g]==src.counts(s)[g] for g in k)
        rows.append((n,a[k][0],b[k][0],len(a),same,a[k][1],b[k][1]))
        if a[k][0]!=b[k][0] or a[k][1]!=a[k][0] or b[k][1]!=b[k][0]:
            print(n, k, a[k], b[k])
assert not cohort
print('unpaired',sorted(missing))
def summary(label,rs):
    counts=Counter((x[1],x[2]) for x in rs)
    result=tuple(counts[k] for k in [(True,True),(True,False),(False,True),(False,False)])
    print(label,len(rs),result)
    return result
summary('all',rows)
summary('single',[x for x in rows if x[3]==1])
summary('equal N',[x for x in rows if x[4]])
summary('different N',[x for x in rows if not x[4]])
summary('CI',[ (x[0],x[5],x[6]) for x in rows if None not in x[5:] ])
summary('any by study',studies)

repairs={'NCT01034462','NCT01727726'}
summary('strict',[x for x in rows if x[0] not in repairs])
summary('strict trials',[x for x in studies if x[0] not in repairs])
assert summary('verified pairs',rows)==(19,7,1,32)
assert summary('verified records',studies)==(15,4,0,16)
assert summary('strict check',[x for x in rows if x[0] not in repairs])==(18,6,0,32)
assert len(missing)==7 and sum(x[1] for x in missing)==12 and not any(x[2] for x in missing)
assert len({n for n,a,b,*_ in rows if a and not b})==6
assert {n for n,a,b in studies if a and not b}=={'NCT00105196','NCT01153009','NCT01469377','NCT02196506'}

assert [n for n,a in absent if a]==['NCT00876343']*2
print('MADRS-only tests available',len(absent),'crossing',sum(a for n,a in absent))
