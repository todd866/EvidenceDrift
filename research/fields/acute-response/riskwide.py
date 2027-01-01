"""Matched acute trials only. Same inputs as riskgate.py. Report every estimable pair."""
from contextlib import redirect_stdout
from io import StringIO
from collections import defaultdict, Counter
from math import log, exp, sqrt
with redirect_stdout(StringIO()):
    from riskgate import groups,book,b,estimate

# First of two adjacent Lancet rows and NICE row. None = no direct link used.
# Schoemaker combines two records, Thase lacks a direct match. No inferred aliases in NICE.
links={
    'Alexopoulos 2004':(325,None),'Behnke 2003':(610,58),'Burke 2002':(None,88),
    'Clerc 2001':(559,None),'Colonna 2005':(328,116),'Ekselius 1997':(916,161),
    'Khan 2007':(339,333),'Leinonen 1999':(602,367),'Lepola 2003':(303,369),
    'Moore 2005':(330,442),'Nemeroff 1995':(503,None),'Nierenberg 2007':(271,466),
    'Rossini 2005':(519,None),'SCT-MD-02':(300,None),'Schoemaker 2002':(None,None),
    'Stahl 2000':(200,None),'Thase 2000':(None,None),'Ventura 2007':(318,635),
    'Wade 2007':(337,643),'Yevtushenko 2007':(345,665)}
assert set(links)=={k for k,v in groups.items() if len({a for a,_,_ in v})==2}
def collect(which):
    out=defaultdict(dict)
    for label,ids in links.items():
        i=ids[which]
        if not i:continue
        drugs=tuple(sorted(a for a,_,_ in groups[label]))
        if which==0:
            x,y=book[i-1:i+1]
            assert x[0]==y[0] and label.replace(' ','') in x[0] and x[15]==y[15]
            arms={r[2]:tuple(r[k] for k in (3,4,6,11,12)) for r in (x,y)}
            weeks=x[15]
        else:
            r=b[i-1]
            assert r[0]==label
            weeks=r[4]
            arms={}
            for drug in drugs:
                offsets=[o for o in range(0,170,34) if str(r[o+6]).lower()==drug]
                assert offsets
                def total(k):
                    vals=[r[o+k] for o in offsets]
                    return sum(vals) if all(isinstance(v,int) for v in vals) else None
                arms[drug]=tuple(total(k) for k in (38,16,12,9,8))
        assert set(arms)==set(drugs)
        if 6<=weeks<=12:
            out[drugs][label]=[arms[d] for d in drugs]
    return out

def grade(label,drug):
    return next(v[4] for a,_,v in groups[label] if a==drug)

def common(rows,k):
    # Unrounded for comparison with one.
    weights=[1/(1/x[k]-1/x[0]+1/y[k]-1/y[0]) for x,y in rows]
    m=sum(w*log((x[k]/x[0])/(y[k]/y[0])) for w,(x,y) in zip(weights,rows))/sum(weights)
    h=1.96/sqrt(sum(weights))
    result=tuple(exp(z) for z in (m,m-h,m+h))
    assert tuple(round(v,4) for v in result)==estimate(rows,k,False)
    return result

def scan(which):
    data=collect(which)
    counts=Counter()
    print("source",which,"trials",sum(map(len,data.values())))
    for drugs,records in data.items():
        for k,endpoint in enumerate(['response','remission','all','adverse'],1):
            eligible=[l for l,pair in records.items() if all(isinstance(r[k],int) and 0<r[k]<r[0] for r in pair)
                      and all(grade(l,d)!='-' for d in drugs)]
            if not eligible:continue
            sets=[[l for l in eligible if grade(l,d)!='H'] for d in drugs]
            print('sets',drugs,endpoint,eligible,sets)
            counts['cells']+=1
            if sets[0]==sets[1]:
                counts['same nonempty' if sets[0] else 'both empty']+=1
                continue
            if not all(sets):
                counts['one empty']+=1
                print('empty',drugs,endpoint,sets)
                continue
            counts['both changed set']+=1
            ci=[common([records[l] for l in ls],k) for ls in sets]
            print('compare',drugs,endpoint,sets,ci)
            counts['flip']+=int((ci[0][0]-1)*(ci[1][0]-1)<0)
            counts['cross']+=int((ci[0][1]<=1<=ci[0][2])!=(ci[1][1]<=1<=ci[1][2]))
    print(dict(counts))
    return counts
for which,expected in enumerate([(31,19,1,7,4,1,0),(18,11,0,2,5,0,1)]):
    c=scan(which)
    assert tuple(c[k] for k in ['cells','same nonempty','both empty','one empty','both changed set','flip','cross'])==expected

assert (b[664][13],b[664][47])==(10,10)
for i in (344,345):
    assert book[i][8]==108 and book[i][10]=='MADRS<=10or11or12'
for which in (0,1):
    c,e=collect(which)['citalopram','escitalopram']['Yevtushenko 2007']
    assert (e[:2],c[:2])==((109,103),(110,90))
    assert (e[2],c[2])==[(97,55),(89,31)][which]
    print("remission",which,common([(e,c)],2),100*(e[2]/109-c[2]/110))
for pct,count in [(898,97),(509,55),(954,103),(833,90)]:
    assert [x for x in range(109) if abs(2000*x-216*pct)<=108]==[count]
