"""Independent coding, post hoc endpoint and hospital sensitivity checks."""
import csv,math
from collections import Counter,defaultdict
from itertools import product
from response import joint,F

def classify(x):
    severe=x['RCONSC'] in ['D','U']
    deficits=8-sum(x['RDEF%d'%j]=='N' for j in range(1,9))
    return severe or deficits>=5 or (int(x['AGE'])>=75 and deficits>=3)

def effect(data,name,fn,report=True):
    clusters=defaultdict(Counter)
    cell=Counter()
    for x in data:
        value=fn(x)
        if value is None:continue
        g=classify(x),x['RXASP']=='Y'
        for z in [cell,clusters[x['HOSPNUM']]]:
            z[g,0]+=1
            z[g,1]+=int(value)
    keys=list(product([False,True],repeat=2))
    mu=[cell[g,1]/cell[g,0] for g in keys]
    contrasts=[mu[0]-mu[1],mu[2]-mu[3]]
    diff=contrasts[1]-contrasts[0]
    influence=[]
    for counts in clusters.values():
        influence.append(sum(w*(counts[g,1]-avg*counts[g,0])/cell[g,0] for g,avg,w in zip(keys,mu,[-1,1,1,-1])))
    assert abs(sum(influence))<1e-10
    h=len(clusters)
    err=math.sqrt(sum(v*v for v in influence)*h/(h-1))
    if report:print(name,h,*[round(v*1000,3) for v in [*contrasts,diff,diff-1.96*err,diff+1.96*err]])
    return diff, sum(p*(1-p)/cell[g,0] for g,p in zip(keys,mu))

def test():
    # Exhaust every 2x2 population through size 20, without assuming a shared denominator.
    for n in range(1,21):
        for c,t in product(range(n+1),repeat=2):
            tables=[(F(c-d,n),F(t-d,n),F(d,n),F(n-c-t+d,n)) for d in range(n+1)
                    if c>=d and t>=d and n-c-t+d>=0]
            assert joint(F(c,n),F(t,n))==[min(tables),max(tables)]
    print("bounds grid passed")

if __name__=="__main__":
    test()
    with open('ist.csv') as f: data=list(csv.DictReader(f))
    def occ(codes):
        return lambda r: r["OCCODE"] in codes if r["OCCODE"] in ['1','2','3','4'] else None
    print("endpoint hospital_codes low_benefit high_benefit difference cluster_low cluster_high per1000")
    delta,_=effect(data,"composite",occ("12"))
    assert round(delta*1000,3)==-27.742
    death,_=effect(data,"death",occ("1"))
    dep,_=effect(data,"dependent_alive",occ("2"))
    assert abs(delta-death-dep)<1e-12
    effect(data,"not_fully_recovered",occ("123"))
    effect(data,"death_or_stroke_14d",lambda r:'1' in [r['STRK14'],r['ID14']])
    effect(data,"death_14d",lambda r:r['ID14']=='1')
    effect(data,"ischaemic_or_indeterminate_14d",lambda r:'1' in [r['ISC14'],r['NK14']])
    a,v=effect([r for r in data if r['RXHEP']=='N'],"no_heparin",occ("12"))
    b,w=effect([r for r in data if r['RXHEP']!='N'],"with_heparin",occ("12"))
    print("heparin triple difference, independent-cell interval",*(round(x*1000,3) for x in [b-a,b-a-1.96*math.sqrt(v+w),b-a+1.96*math.sqrt(v+w)]))
