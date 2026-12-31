"""Published aggregate comparisons only. No synthetic patient records."""
from posted import Path,read,key,inspect,table
from math import isclose

def verify():
    records={key(x):x for f in Path('posted').glob('*.json') for x in read(f)['studies']}
    assert len(records)==264
    late=[]
    for k,x in sorted(records.items()):
        flags=inspect(x)[0]
        if flags['interval'] and not flags['first']:
            late.append(k)
            ms=[m for m in x['resultsSection']['outcomeMeasuresModule']['outcomeMeasures'] if m['type']=='PRIMARY']
            i=next(j for j,m in enumerate(ms) if table(m)[3])
            print(k,'first interval table',i+1,'of',len(ms),ms[i]['title'])
    assert late==['NCT02609386','NCT02819518','NCT03205488','NCT03779048']
    t=records[late[-1]]['resultsSection']['outcomeMeasuresModule']['outcomeMeasures']
    assert t[0]['title']=='Phase 1: Percent Weight Loss'
    assert t[5]['title']=='Phase 2: Percent Weight Loss'
    assert [int(g['value']) for g in t[5]['denoms'][0]['counts']]==[38,38]
    a,b=[float(m['value']) for m in t[5]['classes'][0]['categories'][0]['measurements']]
    lo,v,hi,*_=table(t[5])[3][0]
    assert (a,b)==(2.8,5.9) and isclose(b-a,float(v))
    assert list(map(float,[lo,v,hi]))==[1.1,3.1,5.1]
    # The full report gives phase 2 counts of 76 and 55.
    print('selective minus no addition, points and scaled limits',
          *[round(76/131*float(x),4) for x in (v,lo,hi)])
    for assumed in [-1,0,1]:
        print('hypothetical responder effect',assumed,
              'universal minus selective',round(55/131*assumed,4))
if __name__=='__main__':verify()
