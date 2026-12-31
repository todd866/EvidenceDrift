"""Three cited parent trials. Optional folder of saved NCT*.json API responses."""
import json, sys, urllib.request
from pathlib import Path
from math import sqrt
from decimal import Decimal as D

def study(n):
    name='NCT'+n
    if len(sys.argv)>1:
        t=json.loads((Path(sys.argv[1])/(name+'.json')).read_bytes())
    else:
        with urllib.request.urlopen('https://clinicaltrials.gov/api/v2/studies/'+name) as r:
            t=json.load(r)
    assert t['protocolSection']['identificationModule']['nctId']==name
    return t['resultsSection']['outcomeMeasuresModule']['outcomeMeasures']

def read(o,ix,classes,arm):
    for k,j in zip(ix,classes,strict=True):
        a=o['analyses'][k]
        c=o['classes'][j]
        v,l,h=[D(a[t]) for t in ('paramValue','ciLowerLimit','ciUpperLimit')]
        m={x['groupId']:D(x['value']) for x in c['categories'][0]['measurements']}
        drug,control=o['groups'][arm],o['groups'][-1]
        assert 'Brexpiprazole' in drug['title'] and 'Placebo' in control['title']
        diff=m[drug['id']]-m[control['id']]
        assert a['ciPctValue']=='95' and l<v<h
        yield (v,l,h,a['groupIds']==[drug['id'],control['id']],diff)

p,q,d=map(study,['01360645','01360632','01727726'])
for final in [0,1]:
    rows=[list(read(p[12+final],[1,3,5],[1,3,5],0)),
          list(read(q[6+final],[3,7,11],[1,3,5],1)),
          list(read(d[8],[0,2,4],[0,1,2],0))]
    for label,col in zip(['work','social','family'],zip(*rows)):
        # Explicit sensitivity only. Delphinus analysis links point at quetiapine.
        # Require the reported difference to match placebo uniquely for this drug.
        a,b,c=col
        assert not c[3] and abs(c[0]-c[4])<=D('.015')
        j=['work','social','family'].index(label)
        m={x['groupId']:D(x['value']) for x in d[8]['classes'][j]['categories'][0]['measurements']}
        assert d[8]['analyses'][2*j]['groupIds']==['OG000','OG001']
        assert abs(m['OG000']-m['OG001']-c[0])>D('.015')
        col=(a,b,(*c[:3],True,c[4]))
        bad=[(i,str(v),ok,str(diff)) for i,(v,l,h,ok,diff) in enumerate(col)
             if not ok or abs(diff-v)>D('.015')]
        print(final,label,bad,end=' ')
        if bad:
            print('withheld')
            continue
        w=[(3.92/float(h-l))**2 for v,l,h,ok,diff in col]
        x=sum(float(a[0])*b for a,b in zip(col,w))/sum(w)
        e=1.96/sqrt(sum(w))
        print(*(round(t,3) for t in [x,x-e,x+e]))
