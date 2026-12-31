"""Conditional interval audit. Uses the same registry snapshot as sds_claim.py."""
import contextlib, io
from math import hypot, erfc, sqrt
from decimal import Decimal as D
with contextlib.redirect_stdout(io.StringIO()):
    import sds_claim as audit

# NCT suffix, analysis index, reported units per domain point, p, benefit interval.
# Positive benefit = placebo change minus drug change.
checks = [
 ('00105196',0,1,'.075','-.04','.88'),
 ('00969709',0,3,'.1687','-.60','3.42'),
 ('01153009',1,3,'.427','-1.29','3.05'),
 ('01153009',2,3,'.078','-.22','4.19'),
 ('01469377',1,3,'.1140','0','2.8'),
 ('01727726',0,1,'.1334','-.07','.52'),
 ('02196506',0,1,'.3331','-.23','.66')]
def outcomes(n):
    t,=[t for t in audit.src.result['studies'] if t['protocolSection']['identificationModule']['nctId']=='NCT'+n]
    os=t['resultsSection']['outcomeMeasuresModule']['outcomeMeasures']
    return [audit.src.first(os,p) for p in (r'montgomery|madrs',r'sheehan disability|\bSDS\b')]

assert sorted(n for n,a,b,*_ in audit.rows if a and not b)==sorted('NCT'+x[0] for x in checks)
for n,j,k,p,lo,hi in checks:
    m,s=outcomes(n)
    a=s['analyses'][j]
    assert D(a['pValue'])==D(p) and D(m['analyses'][j]['pValue'].lstrip('<'))<D('.05')
    assert -D(a['ciUpperLimit'])==D(lo) and -D(a['ciLowerLimit'])==D(hi)
    assert D(lo)<=0 < -D(a['paramValue']) < D(hi)
    assert D(lo) > -D(k)/2 and D(hi)>=D(k)/2
assert sum(D(hi)>=k for _,_,k,_,_,hi in checks)==3

A,B=[outcomes(n) for n in ('01140906','01153009')]
names=['Placebo','Vortioxetine 15 mg','Vortioxetine 20 mg','Duloxetine 60 mg']
for m,s in (A,B):
    for o in (m,s):
        assert [g['title'] for g in o['groups']]==names and o['timeFrame']=='Baseline and Week 8'
        assert all(a['groupIds']==['OG000','OG00'+str(j)] for j,a in enumerate(o['analyses'],1))
    print('MADRS and SDS denominators',*[sum(audit.src.counts(o).values()) for o in (m,s)])
def gains(o):
    return [-D(r['value']) for r in sorted(o['classes'][0]['categories'][0]['measurements'],key=lambda x:x['groupId'])]
def half(a):
    return (float(a['ciUpperLimit'])-float(a['ciLowerLimit']))/2
for first,second in zip(A,B):
    x,y=gains(first),gains(second)
    print('means',x,y)
    for j,(a,b) in enumerate(zip(first['analyses'],second['analyses']),1):
        effect=D(b['paramValue'])-D(a['paramValue'])
        assert abs(x[j]-x[0]+D(a['paramValue']))<=D('.06')
        assert abs(y[j]-y[0]+D(b['paramValue']))<=D('.06')
        width=hypot(half(a),half(b))
        p=erfc(float(effect)*1.96/width/sqrt(2))
        print(names[j], 'active shift',x[j]-y[j], 'placebo shift',y[0]-x[0],
              'contrast change',effect,'limits',round(float(effect)-width,3),round(float(effect)+width,3),
              'p',round(p,5),'Bonferroni',round(min(1,6*p),5))
