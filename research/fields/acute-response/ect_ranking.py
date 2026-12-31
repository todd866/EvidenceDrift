"""Gowda 2018 Table 3 and a 2019 citation. Synthetic histograms only."""
from hashlib import sha256
from urllib.request import urlopen
import xml.etree.ElementTree as ET

groups = ['physical','chemical','ECT','isolation','involuntary medication']
for rows in [[(480,326),(425,263),(306,365),(444,337),(451,312)],
             [(227,170),(214,137),(148,187),(202,176),(215,165)]]:
    for f in (lambda a,b:a,lambda a,b:a-b):
        print(sorted([(f(*r),name) for r,name in zip(rows,groups)],reverse=True))

# Rows both, physical only, chemical only, neither. Columns scores 0..5.
def witness(k):
    assert 0<=k<=3
    return [[0,0,0,0,k,34-k],[0,0,1,0,5-k,k],
            [0,0,10,0,57-k,15+k],[0,12,17,46,k,3-k]]
def combine(w,indices):
    return [sum(w[i][j] for i in indices) for j in range(6)]
def total(hist):
    return sum(i*n for i,n in enumerate(hist))
def mean(hist):
    return total(hist)/sum(hist)
for ids,n,v in [([0,1],40,480),([2,3],160,326),([0,2],116,425),([1,3],84,263)]:
    h=combine(witness(0),ids)
    assert h==combine(witness(3),ids) and sum(h)==n
    assert (2*v-1)*n<=200*total(h)<(2*v+1)*n
for k in (0,3):
    w=witness(k)
    assert [sum(row) for row in w]==[34,6,82,78]
    print('exclusive',k,mean(w[1]),mean(w[2]))
    assert (mean(w[1])>mean(w[2]))==(k==3)

raw=urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC6425791.1/PMC6425791.1.xml',timeout=25).read()
assert sha256(raw).hexdigest()=='06bd3f320e66a4a1c6dfb7e2647a7705be4fba17e4e75fd4844ba69361304d40'
root=ET.fromstring(raw)
para,=[p for p in root.iter('p') if 'finally ECT' in ''.join(p.itertext()) and len(''.join(p.itertext()))<600]
assert 'decide which form of coercion to use' in ''.join(para.itertext())
link=para.find('xref').attrib['rid']
assert '10.1016/j.ajp.2018.05.024' in ''.join(root.find(f".//ref[@id='{link}']").itertext())
print('citation verified',link)
