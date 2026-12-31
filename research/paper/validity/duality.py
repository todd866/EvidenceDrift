"""Threshold decisions from printed values, without assuming test inversion."""
import re
from decimal import Decimal
from collections import Counter
from posted import Path,read,key,number,hashlib

def probability(s):
    if not s:return 'absent'
    m=re.fullmatch(r'(<=|>=|<|>|=|≤|≥)?\s*([-+.0-9Ee]+)',s.strip())
    if not m:return 'unresolved'
    op=m[1]
    x=number(m[2])
    cut=Decimal('0.05')
    if x is None or not 0<=x<=1:return 'unresolved'
    if op in ('<','<=','≤'):
        return 'yes' if x and (x<cut or x==cut and op=='<') else 'unresolved'
    if op in ('>','>=','≥'):
        return 'no' if x>=cut and not (x==1 and op=='>') else 'unresolved'
    return 'boundary' if x==cut else 'yes' if x<cut else 'no'

def classify(a):
    if number(a.get('ciPctValue'))!=95:return 'other_level'
    p=probability(a.get('pValue'))
    if p in ('absent','unresolved'):return p
    t=a.get('paramType','').lower()
    if 'ratio' in t or 'cox proportional hazard' in t:null=1
    elif 'difference' in t or t=='beta coefficient':null=0
    else:return 'scale'
    lo,hi=map(number,(a['ciLowerLimit'],a['ciUpperLimit']))
    if null in (lo,hi) or p=='boundary':return 'boundary'
    return 'CI_'+('yes' if hi<null or lo>null else 'no')+'_p_'+p

def run():
    rows=[]
    for f in sorted(Path('posted').glob('*.json')):
        for x in read(f)['studies']:
            for i,m in enumerate(x['resultsSection']['outcomeMeasuresModule']['outcomeMeasures'],1):
                if m['type']!='PRIMARY':continue
                groups={g['id'] for g in m.get('groups',[])}
                for j,a in enumerate(m.get('analyses',[]),1):
                    ids=set(a.get('groupIds',[]))
                    if len(ids)<2 or not ids<=groups or a.get('ciNumSides')!='TWO_SIDED':continue
                    if all(number(a.get(k)) is not None for k in ['ciLowerLimit','paramValue','ciUpperLimit']):
                        rows.append((key(x),i,j,classify(a),a))
    assert len(rows)==187 and len({r[0] for r in rows})==77
    print('class analyses trials')
    for c,n in sorted(Counter(r[3] for r in rows).items()):
        print(c,n,len({r[0] for r in rows if r[3]==c}))
    valid=[r for r in rows if r[3].startswith('CI_')]
    print('classifiable',len(valid),len({r[0] for r in valid}))
    match={'CI_yes_p_yes','CI_no_p_no'}
    ctrl=sorted({r[0] for r in valid if r[3] in match},key=lambda k:hashlib.sha256(('duality-v1/'+k).encode()).digest())[:2]
    for k,i,j,c,a in sorted(rows):
        if c in match and k in ctrl:ctrl.remove(k)
        elif c not in ('boundary','CI_yes_p_no','CI_no_p_yes','unresolved','scale'):continue
        print(k,i,j,c,*[a.get(t,'-') for t in ('paramType','paramValue','ciLowerLimit','ciUpperLimit','pValue','statisticalMethod','nonInferiorityType')])
if __name__=='__main__':run()
