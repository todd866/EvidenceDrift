"""Study-level publication label contrasts in GRISELDA v2."""
from network import trials,fit
from cross import groups,drug,rows
from collections import defaultdict,Counter
from itertools import combinations
import numpy as np

def comparisons(endpoint,restriction):
    for study,g in groups.items():
        raw=[rows[i] for ids in g.values() for i in ids]
        years={r[1] for r in raw}
        assert len(years)==1
        label=years.pop()
        pub=type(label)==int
        assert pub or label.lower()=='unpublished'
        names=sorted({drug(r) for r in raw})
        for a,b in combinations(names,2):
            if a=='placebo': a,b=b,a
            part=[r for r in raw if drug(r) in (a,b)]
            if any(type(r[endpoint]) not in (int,float) for r in part):continue
            if restriction=='reported' and any(r[5]!=0 for r in part):continue
            if restriction=='two' and len(raw)!=2:continue
            if restriction=='joint' and any(type(r[k]) not in (int,float) for r in part for k in (4,6,11)):continue
            key=(a,b)
            if restriction in ('design','scale'):
                if not all(isinstance(r[15],(int,float)) for r in part):continue
                key+=(len(raw),tuple(sorted({r[15] for r in part})))
                if restriction=='scale':
                    if any(r[9] in ('*','Others',None) for r in part):continue
                    key+=(tuple(sorted({r[9] for r in part})),)
            def rate(d):
                arms=[r for r in part if drug(r)==d]
                return sum(r[endpoint] for r in arms)/sum(r[3] for r in arms)
            yield key,pub,study,rate(a),rate(b)

def compare(endpoint,restriction,omit=None,verbose=True):
    allrows=[r for r in comparisons(endpoint,restriction) if r[0][1]=="placebo" and r[0][0]!=omit]
    labels=defaultdict(set)
    for key,p,*_ in allrows:labels[key].add(p)
    rs=[r for r in allrows if len(labels[r[0]])==2]
    ns=Counter(r[2] for r in rs)
    # Total weight one per contributing trial, divided over eligible contrasts.
    cells=defaultdict(list)
    for k,p,s,x,y in rs:cells[k].append((p,s,x,y,1/ns[s]))
    W=0
    means=np.zeros((2,2))
    score=defaultdict(float)
    for k,vals in cells.items():
        counts=[sum(w for p,s,x,y,w in vals if p==j) for j in range(2)]
        weight=counts[0]*counts[1]/sum(counts)
        W+=weight
        for j in range(2):
            v=sum(w*np.array([x,y]) for p,s,x,y,w in vals if p==j)/counts[j]
            means[j]+=weight*v
            for p,s,x,y,w in vals:
                if p==j:
                    score[s]+=(2*j-1)*weight*w*((x-y)-(v[0]-v[1]))/counts[j]
    means*=100/W
    d=means[:,0]-means[:,1]
    se=np.linalg.norm(list(score.values()))*100/W
    gap=d[1]-d[0]
    assert abs(sum(score.values()))<1e-8
    if verbose: print(endpoint,restriction,len(cells),[len({s for k,p,s,*_ in rs if p==j}) for j in (1,0)],
        np.round([*d[::-1],gap,gap-1.96*se,gap+1.96*se,*(means[1]-means[0])],3).tolist())
    return gap

if __name__=='__main__':
    print('labels',Counter(type(rows[next(iter(next(iter(g.values()))))][1])==int for g in groups.values()))
    for ep in (4,6,11,12):
        for mode in (['base','reported','two','design','scale','joint'] if ep==4 else ['base','joint']):
            compare(ep,mode)
    train=[t for t in trials() if type(t[1])==int]
    predict=fit(train)
    for ctl in (True,False):
        tests=[(k,s,x-y,predict(k)) for k,p,s,x,y in comparisons(4,'base') if not p and (k[1]=='placebo')==ctl]
        assert all(t[1] not in {u[0] for u in train} for t in tests)
        use=[(k,s,d,v) for k,s,d,v in tests if v is not None]
        print('holdout',ctl,len(tests),len(use),len({s for _,s,_,_ in use}),sum(d*v>0 for _,_,d,v in use),
            sum(d*v==0 for _,_,d,v in use),round(50*np.mean([d*np.sign(v) for _,_,d,v in use]),3))
    for ep in (4,6,11,12):
        dt=defaultdict(lambda:[[],[]])
        for k,p,s,x,y in comparisons(ep,'base'):
            if k[1]=='placebo':dt[k][int(p)].append(100*(x-y))
        common=[k for k in dt if all(dt[k])]
        gap=[np.mean(dt[k][1])-np.mean(dt[k][0]) for k in common]
        leave=[compare(ep,'base',omit=k[0],verbose=False) for k in common]
        print('stability',ep,len(common),sum(float(v)>0 for v in gap),np.round([np.mean(gap),min(leave),max(leave)],3).tolist())
    for mode in ('base','joint','scale'):
        rs=list(comparisons(4,mode))
        sets=[{r[0] for r in rs if r[1]==p and r[0][1]=='placebo'} for p in (False,True)]
        subset=[r for r in rs if r[0] in sets[0]&sets[1]]
        # Check the standardized difference via weighted within-cell residualization.
        freq=Counter(r[2] for r in subset)
        keys=sorted(sets[0]&sets[1])
        X=np.array([[int(k==j) for j in keys]+[int(p)] for k,p,*_ in subset])
        y=np.array([x-z for k,p,s,x,z in subset])
        root=np.sqrt([1/freq[r[2]] for r in subset])
        slope=np.linalg.lstsq(X*root[:,None],y*root,rcond=None)[0][-1]*100
        assert abs(slope-compare(4,mode,verbose=False))<1e-8
    for p in (True,False):
        cells={s:[rows[i] for ids in g.values() for i in ids] for s,g in groups.items()}
        studies=[rr for rr in cells.values() if (type(rr[0][1])==int)==p and any(drug(x)=='placebo' for x in rr)]
        print("eligible placebo",p,len(studies),sum(all(type(x[4]) in (int,float) for x in rr) for rr in studies))
    for ep in [4,6,11,12]:
        cells=defaultdict(lambda:[[],[]])
        for (d,c),p,s,x,y in comparisons(ep,'base'):
            if c=='placebo': cells[d][int(p)].append((s,100*(x-y)))
        cells={k:v for k,v in cells.items() if all(v)}
        robust=[(k,len(a),len(b),round(float(np.mean([v for _,v in b])-np.mean([v for _,v in a])),3))
                for k,(a,b) in cells.items() if min(len(a),len(b))>=3]
        print('at least three',ep,len(robust),sum(d>0 for _,_,_,d in robust))
        if ep==4:print('support',robust)
        # Stress-test coding ambiguity, using author-and-year forms only
        # in the dated set and excluding undated labels containing a year.
        import re
        stringent=[]
        for k,(a,b) in cells.items():
            a1=[v for s,v in a if not re.search(r'[A-Za-z]{3,} *(19|20)[0-9]{2}',str(s))]
            b1=[v for s,v in b if re.search(r'[A-Za-z]{3,} *(19|20)[0-9]{2}',str(s))]
            if a1 and b1: stringent.append(float(np.mean(b1)-np.mean(a1)))
        print('stringent',ep,len(stringent),sum(v>0 for v in stringent),round(float(np.mean(stringent)),3))
