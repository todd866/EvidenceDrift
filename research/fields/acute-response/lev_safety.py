from math import exp, log, sqrt, erfc
import json, sys
from pathlib import Path
from urllib.request import urlopen
# Drug N, stopped, adverse-event stops, then corresponding placebo counts.
rows=[('Asnis',178,48,13,176,38,3),
      ('Asnis',179,58,26,176,38,3),
      ('Asnis',180,63,12,176,38,3),
      ('Bakish',188,43,12,186,32,3),
      ('Bakish',188,46,19,186,32,3),
      ('Gommoll',175,40,14,182,33,4),
      ('Sambunaris',217,54,17,217,45,7),
      ('Montgomery',278,53,26,279,68,18)]
def check_flow():
    actual=[]
    for name,key in [('Asnis','00969709'),('Bakish','01377194'),
                     ('Gommoll','00969150'),('Sambunaris','01034462')]:
        n='NCT'+key
        if len(sys.argv)>1:
            t=json.loads((Path(sys.argv[1])/(n+'.json')).read_bytes())
        else:
            with urlopen('https://clinicaltrials.gov/api/v2/studies/'+n) as f:
                t=json.load(f)
        assert t['protocolSection']['identificationModule']['nctId']==n
        flow=t['resultsSection']['participantFlowModule']
        p,=flow['periods']
        def byid(v):
            return {a['groupId']:int(a['numSubjects']) for a in v}
        ms={m['type']:byid(m['achievements']) for m in p['milestones']}
        ae,=[byid(z['reasons']) for z in p['dropWithdraws'] if z['type']=='Adverse Event']
        def counts(g):
            i=g['id']
            start=ms['STARTED'][i]
            return start,start-ms['COMPLETED'][i],ae[i]
        c,*drug=flow['groups']
        assert c['title']=='Placebo'
        for g in drug:
            assert 'Levomilnacipran' in g['title']
            actual.append((name,*counts(g),*counts(c)))
    assert actual==rows[:-1]
    # FDA Table 21 treated/completers, trial abstract AE withdrawal rates.
    assert rows[-1]==('Montgomery',278,278-225,26,279,279-211,18)
    assert [round(100*a/n,1) for a,n in [(26,278),(18,279)]]==[9.4,6.5]
check_flow()

def collapse(rows):
    result={}
    for name,n,r,m,*p in rows:
        totals=result.setdefault(name,[0,0,0]+p)
        assert totals[3:]==p
        for j,x in enumerate([n,r,m]):totals[j]+=x
    return [(k,*v) for k,v in result.items()]
def meta(rows,j):
    samples=[(x[j],x[1],x[j+3],x[4]) for x in rows]
    y=[log((a/n)/(b/m)) for a,n,b,m in samples]
    v=[1/a-1/n+1/b-1/m for a,n,b,m in samples]
    w=[1/u for u in v]
    mh=log(sum(a*m/(n+m) for a,n,b,m in samples)/sum(b*n/(n+m) for a,n,b,m in samples))
    q=sum(u*(t-mh)**2 for u,t in zip(w,y))
    df=len(rows)-1
    tau=max(0,(q-df)/(sum(w)-sum(u*u for u in w)/sum(w)))
    w=[1/(u+tau) for u in v]
    est=sum(u*t for u,t in zip(w,y))/sum(w)
    se=1/sqrt(sum(w))
    mhse=sqrt(sum(((a+b)*n*m/(n+m)**2-a*b/(n+m)) for a,n,b,m in samples)/
              (sum(a*m/(n+m) for a,n,b,m in samples)*sum(b*n/(n+m) for a,n,b,m in samples)))
    if q>=2*df:
        print('fixed sensitivity',exp(mh),exp(mh-1.96*mhse),exp(mh+1.96*mhse))
        mh,mhse=est,se
    bounds=[round(exp(mh+i*1.96*mhse),2) for i in [0,-1,1]]
    expected={(8,2):[1.24,1.09,1.42],(8,3):[3.15,2.26,4.39],
              (5,2):[1.18,.94,1.49],(5,3):[2.75,1.87,4.05]}
    assert bounds==expected[len(rows),j]
    print([sum(x) for x in zip(*samples)],*[round(exp(mh+i*1.96*mhse),4) for i in [0,-1,1]],round(100*max(0,1-df/q),2),erfc(abs(mh/mhse)/sqrt(2)))
for group in [rows,collapse(rows)]:
    for j in [2,3]:meta(group,j)
