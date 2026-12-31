"""Compare CD006528 forest plots 2.2, 2.5 and paired continuation plots."""
from check import data,pool
from itertools import product
from math import exp,log,sqrt

response=[(n,m,a,b) for n,m,_,_,a,b in data]
events=[(89,89),(7,4),(21,16),(58,61),(14,16),(5,4),
        (52,42),(48,35),(52,35),(76,73),(45,35),(89,99)]
remission=[(row[0],row[1],a,b) for row,(a,b) in zip(data,events,strict=True)]
assert tuple(map(sum,zip(*remission)))==(1314,1312,556,509)
gaps=[(j,max(0,c-a),max(0,d-b)) for j,((n,m,a,b),(_,_,c,d))
      in enumerate(zip(response,remission),1) if c>a or d>b]
print("apparent gaps",gaps)
assert gaps==[(9,14,1)]
assert (104+101,105+102,43+46,54+45)==remission[-1]
for label,rows in [('reported',remission),('parallel',remission[:-1]+[(104,105,43,54),(101,102,46,45)]),
                   ('subset',remission[6:9]),('subset excluded',remission[6:8]),
                   ('excluded',remission[:8]+remission[9:]),
                   ('response excluded',response[:8]+response[9:])]:
    print(label,pool(rows))
# Minimum L1 changes force equality in both arms. No reconstruction is preferred.
for label,rows in [('response',response),('remission',remission),('subset',remission[6:9])]:
    scenarios=[]
    for a,b in product(range(38,53),range(34,36)):
        edited=rows.copy()
        edited[8 if len(rows)>3 else 2]=(99,98,a,b)
        scenarios.append(pool(edited))
    print(label,len(scenarios),[(min(t),max(t)) for t in list(zip(*scenarios))[::3]])
for n,m in [(99,98),(93,84)]:
    a,b=35,22
    odds=a*(m-b)/(b*(n-a))
    se=sqrt(1/a+1/b+1/(n-a)+1/(m-b))
    print("continuation",n,m,odds,exp(log(odds)-1.96*se),exp(log(odds)+1.96*se))

for outcome,base,split in [
    ('response',response,[(104,105,61,70),(101,102,71,57)]),
    ('remission',remission,[(104,105,43,54),(101,102,46,45)])]:
    assert tuple(map(sum,zip(*split)))==base[-1]
    rows=base[:-1]+split
    ps=[]
    for a,b in product(range(38,53),range(34,36)):
        edited=rows.copy()
        edited[8]=(99,98,a,b)
        ps.append(pool(edited)[3])
    print(outcome,'split and nested',min(ps),max(ps),sum(p<.05 for p in ps))
assert tuple(round(x,2) for x in pool(remission)[:3])==(1.17,.98,1.40)
assert tuple(round(x,2) for x in pool(remission[6:9])[:3])==(1.58,1.16,2.15)
