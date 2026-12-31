"""Screen percentages in the DEPLINK registry cohort."""
from depression_outcomes import out,root,collections,hashlib,json
print(collections.Counter((m.get('unitOfMeasure'),m.get('paramType')) for ms in out.values() for m in ms if 'percent' in m.get('unitOfMeasure','').lower() or '%' in m.get('unitOfMeasure','')).most_common(14))
import re
from fractions import Fraction as F
def fits(value,n,places=None):
    if places is None:
        places=len(value.partition('.')[2])
    p=F(value)
    k=round(p*n/100)
    return abs(100*k-p*n)*2*10**places<=n
assert fits('12',8) and fits('13',8) and not fits('44',30) and fits('44',27)
assert not fits('33.30',3) and fits('33.3',3)
def denominator(node,parent):
    if 'denoms' not in node:return parent
    return {x['groupId']:int(x['value']) for d in node['denoms'] if d['units']=='Participants'
            for x in d['counts'] if x['value'].isdigit()}
model=re.compile(r'adjust|imput|model|kaplan|regression|weight(ed|ing)|estimate[d]? (probabilit|percent)|least.squares|standardiz|mixed.effect|survival analysis|generalized estimating',re.I)
cells=[]
for i,ms in out.items():
    for j,m in enumerate(ms):
        if m.get('paramType')!='NUMBER' or m.get('unitOfMeasure','').strip().lower() not in {
                'percentage of participants','percentage of patients','percent of participants','percent of patients','percentage of participants analyzed','percentage of patients analyzed','percentage of subjects','% of patients'}:continue
        cue=model.search(' '.join(m.get(k,'') for k in ['title','description','populationDescription']))
        for cl in m.get('classes',[]):
            for cat in cl.get('categories',[]):
                counts=denominator(cat,denominator(cl,denominator(m,{})))
                for r in cat.get('measurements',[]):
                    n=counts.get(r['groupId'])
                    val=r.get('value','')
                    if not n or not re.fullmatch(r'\d+(?:\.\d+)?',val) or F(val)>100:continue
                    cells.append((i,j,m['type'],bool(cue),n,val,not fits(val,n),not fits(val,n,0)))
def levels(rows):
    return len(set(r[0] for r in rows)),len(set(r[:2] for r in rows)),len(rows)
for label,subset in [('all',cells),('no cue',[r for r in cells if not r[3]]),
                     ('primary no cue',[r for r in cells if r[2]=='PRIMARY' and not r[3]])]:
    print(label,levels(subset),levels([r for r in subset if r[6]]),levels([r for r in subset if r[7]]))
for i,j in sorted(set(r[:2] for r in cells if r[7] and not r[3] and r[2]=='PRIMARY')):
    print(i,j,out[i][j]['title'][:63],[(r[4],r[5]) for r in cells if r[:2]==(i,j) and r[7]][:4])

# Adjudicate the full short list, and check the two time points independently.
from scipy.stats import chi2_contingency
from xml.etree import ElementTree as ET
assert {r[0] for r in cells if r[7] and not r[3] and r[2]=='PRIMARY'}=={
    'NCT00158054','NCT00644995','NCT01429272'}
def paper(name,digest):
    b=(root/name).read_bytes()
    assert hashlib.sha256(b).hexdigest()==digest
    return ' '.join(''.join(ET.fromstring(b).itertext()).split())
copes=paper('PMC2882253.xml','b11b205d69c0986b13d422530f7e585183e31dbc5306bbbaba9a9003907432e5')
assert 'these percentages are derived from an intent-to-treat, multilevel, repeated-measures logistic regression analysis' in copes
step=paper('PMC3072336.xml','9e44a22f86d70a4e2dae842d6e5cb442968dde89c6caba618ed4372e10329bec')
assert 'complete case analysis' in step and '52% vs. 13%, OR = 7.27' in step
a=json.loads((root/'stepup.json').read_text())['resultsSection']
m=a['outcomeMeasuresModule']['outcomeMeasures'][0]
assert m==out['NCT00644995'][0] and m['timeFrame']=='6 months'
flow=a['participantFlowModule']
assert [g['title'] for g in flow['groups']]==[g['title'] for g in m['groups']]==['Usual Care','Step Up']
def totals(row):
    return [int(v['numSubjects']) for v in row['achievements']]
_,four,six,*_=flow['periods'][0]['milestones']
assert totals(four)==[23,24] and totals(six)==[23,23]
assert [int(v['value']) for v in m['denoms'][0]['counts']]==totals(four)
for period,pc,pt,odds in [(four,26,54,3.35),(six,13,52,7.27)]:
    c,t=totals(period)
    x,y=[round(k*n/100) for k,n in [(pc,c),(pt,t)]]
    assert round(100*x/c)==pc and round(100*y/t)==pt
    assert round(y*(c-x)/x/(t-y),2)==odds
    print(period['type'],x,c,y,t,chi2_contingency([[x,c-x],[y,t-y]],correction=False,lambda_='log-likelihood').pvalue)
