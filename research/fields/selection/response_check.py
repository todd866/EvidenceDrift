"""Integer consistency of a reported percentage and unadjusted binomial contrasts."""
import json,sys
from pathlib import Path
from scipy.stats import chi2_contingency,fisher_exact
from fractions import Fraction as F
root=Path(sys.argv[1])
a=json.loads((root/'bipolar.json').read_text())
assert a['protocolSection']['identificationModule']['nctId']=='NCT01429272'
m=a['resultsSection']['outcomeMeasuresModule']['outcomeMeasures'][0]
assert m['title']=='Treatment Response' and m['unitOfMeasure']=='Percentage of Participants'
def mapping(items):
    return {x['groupId']:int(x['value']) for x in items}
n=mapping(m['denoms'][0]['counts'])
pct=mapping(m['classes'][0]['categories'][0]['measurements'])
def fits(x,d,p):
    return p-F(1,2)<=F(100*x,d)<p+F(1,2)
for g in m['groups']:
    i=g['id']
    print(g['title'],pct[i],n[i],[x for x in range(n[i]+1) if fits(x,n[i],pct[i])])
def test(x,d,y,e):
    t=[[x,d-x],[y,e-y]]
    stat,p,*_=chi2_contingency(t,correction=False,lambda_='log-likelihood')
    return (x,d,y,e,x*(e-y)/((d-x)*y),stat,p,p/2,fisher_exact(t,alternative='greater').pvalue,1/(x/d-y/e))
matches=[]
for d in range(1,n['OG001']+1):
    for e in range(1,n['OG000']+1):
        for x in range(1,d):
            if not fits(x,d,pct['OG001']):continue
            for y in range(1,e):
                if not fits(y,e,pct['OG000']):continue
                r=test(x,d,y,e)
                if round(r[4],2)==2.93 and round(r[5],2)==3.35:matches.append(r)
print('compatible',matches)
assert [r[:4] for r in matches]==[(12,27,6,28)]
for x in range(12,16):print('sensitivity',test(x,30,6,28))
