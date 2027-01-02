"""Compare the 2014 and 2022 lung miR-21 reviews. See LUNG21.md."""
import hashlib,sys,xml.etree.ElementTree as E
from scipy.stats import binomtest
for path,pin in zip(sys.argv[1:3],['23a14103af05bd5324734fc76cea4fe12e2b361c4f509510defef416c39cba67','4520a72fe66f85cc7297d6d974f9b49286bfe0b062cf9820ea13b6c53dc18f4a'],strict=True):
    with open(path,'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==pin
rows=[[''.join(c.itertext()) for c in r] for r in E.parse(sys.argv[1]).findall('.//table-wrap')[0].findall('.//tr')]
assert rows[0][9:13]==['TP','FP','FN','TN']
plot=[(78,69,84,86,76,92),(86,75,93,86,71,95),(61,49,72,83,67,94),(87,70,96,73,54,88),(50,40,60,72,63,80),(80,56,94,100,69,100),(46,35,58,92,81,98)]
def interval(x,n):
    return tuple(round(100*q) for q in binomtest(x,n).proportion_ci())
hits=[0,0]
for row,p in zip(rows[:0:-1],plot,strict=True):
    tp,fp,fn,tn=map(int,row[9:13])
    assert row[2]==f'{tp+fn}({tn+fp})'
    for x,n,(rate,l,h) in [(tp,tp+fn,p[:3]),(tn,tn+fp,p[3:])]:
        assert round(100*x/n)==rate
        for j,ci in enumerate([interval(x,n),interval(rate,100)]):
            hits[j]+=ci==(l,h)
            if not j and ci!=(l,h):print(row[0],ci,(l,h))
print(hits)
assert hits==[14,1]
for path,pin in zip(sys.argv[3:],['6c57cef2c6177f4b102b240ae61dedc691c19f139bb1a6759b8cebb342e15a8f','76710651efcdf1a4657578a4f3f8645966ebcee100e4e7bfa463cd60230daaf4'],strict=True):
    with open(path,'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==pin
t=E.parse(sys.argv[3])
a=[[''.join(c.itertext()) for c in r] for r in t.findall('.//table-wrap')[1].findall('.//tr')]
assert a[0][6:10]==['TP','FP','FN','TN']
import numpy as np
from bivariate import model
x=np.array([list(map(int,r[6:10])) for r in a[1:]])
Y=x[:,[0,3]]
N=Y+x[:,[2,1]]
assert len(x)==32
for i in [51,58]:
    r=next(r for r in a if f'[{i}]' in r[0])
    assert r[6:11]==['48','9','15','21','0.775']
    assert r[4]=='Serum' and 'plasma' in t.find(f".//ref[@id='B{i}']//article-title").text
    print(r[:6])
print('sample size mismatches',[r[0] for r,n in zip(a[1:],N) if r[5]!='/'.join(map(str,n))])
pair=[i for i,r in enumerate(a[1:]) if r[0] in ['Juan [51]','Juan [58]']]
assert len(pair)==2 and pair[-1]==31
spec=np.array([r[4] for r in a[1:]])
print(np.unique(spec,return_counts=True))
for idx in [np.arange(32),np.delete(np.arange(32),pair[0])]:
    print(len(idx),model(Y[idx],N[idx],25)[:3].round(5))
for scenario in ['as printed','move both','move one and omit 51']:
    group=spec.astype(object)
    if scenario!='as printed':group[pair]='Plasma'
    if scenario.startswith('move one'):group[pair[0]]='omit'
    for name in ['Serum','Plasma']:
        idx=group==name
        estimate=model(Y[idx],N[idx],25)[:2]
        np.testing.assert_allclose(estimate,model(Y[idx],N[idx],15)[:2],rtol=.001)
        print(scenario,name,idx.sum(),estimate.round(5))
