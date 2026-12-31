"""Figure 1, primary analysis, PMC5346512. Negative SDS contrasts favour drug.
Image BRB3-7-e00622-g001.jpg SHA256 e67ee54fb1072846a866ff8955733b883495148b062d59f99d37536b94e2fd8d.
"""
from math import sqrt
from scipy.stats import t
from itertools import combinations
# NCT suffix, then dose: (drug n, change minus placebo, standard error)
studies = {
 '00635219':{5:(100,-.50,1),10:(97,-2.10,1)},
 '00735709':{5:(97,-1.11,.99),10:(83,-1.54,1.03)},
 '01140906':{15:(65,-3.24,1.16),20:(80,-3.92,1.11)},
 '01153009':{15:(77,-.05,1.11),20:(77,-.88,1.10)},
 '01163266':{10:(89,-1.39,1.04),20:(77,-2.40,1.07)},
 '01255787':{5:(98,-.09,.85),10:(102,-2.01,.83),20:(106,-.92,.83)},
 '00672958':{5:(179,.01,.78)},
 '00672620':{5:(90,.21,.93)},
 '01179516':{10:(74,-.92,1.25),15:(62,.69,1.32)}}

def pool(rows):
    df=len(rows)-1
    def fit(tau):
        w=[1/(s*s+tau) for _,y,s in rows]
        mu=sum(v*y for v,(_,y,s) in zip(w,rows))/sum(w)
        q=sum(v*(y-mu)**2 for v,(_,y,s) in zip(w,rows))
        return w,mu,q
    w,_,q=fit(0)
    tau2=max(0,(q-df)/(sum(w)-sum(v*v for v in w)/sum(w)))
    w,mu,q2=fit(tau2)
    se=1/sqrt(sum(w))
    delta=t.ppf(.975,df)*se*sqrt(max(1,q2/df))
    return mu,se,mu-1.96*se,mu+1.96*se,mu-delta,mu+delta,[round(v/sum(w)*100,1) for v in w]

for dose,n in [(5,564),(10,445),(15,204),(20,340)]:
    group={k:d[dose] for k,d in studies.items() if dose in d}
    assert sum(v[0] for v in group.values())==n
    for skip in [None,*group]:
        *stats,weights=pool([v for k,v in group.items() if k!=skip])
        print(dose,skip,*[round(s,4) for s in stats],weights if not skip else '')
for a,b in combinations([5,10,15,20],2):
    print(a,b,[(k,round(d[b][1]-d[a][1],2)) for k,d in studies.items() if a in d and b in d])

expected={5:(-.24,.40),10:(-1.68,.45),15:(-.91,1.21),20:(-1.94,.71)}
for dose,(mu,se) in expected.items():
    group=[d[dose] for d in studies.values() if dose in d]
    est=pool(group)
    assert abs(est[0]-mu)<.01 and abs(est[1]-se)<.01
    if dose in (10,20):
        drops=[pool(group[:j]+group[j+1:]) for j in range(len(group))]
        assert sum(v[3]<0 for v in drops)=={10:5,20:3}[dose]
        assert sum(v[5]<0 for v in drops)=={10:3,20:0}[dose]
        assert (est[5]<0)==(dose==10)
assert len([d for d in studies.values() if 10 in d and 20 in d])==2
