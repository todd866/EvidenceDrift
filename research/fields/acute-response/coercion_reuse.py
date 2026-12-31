"""Verify citation paths and diagnostic denominators against pinned PMC XML."""
import hashlib
import re
from urllib.request import urlopen
import xml.etree.ElementTree as ET

def article(i,digest):
    raw=urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{i}.1/PMC{i}.1.xml',timeout=25).read()
    assert hashlib.sha256(raw).hexdigest()==digest
    return ET.fromstring(raw)

def text(node):
    return ' '.join(''.join(node.itertext()).lower().split())

review=article(6673758,'ac072e722426e06acb58dc1db40c5a2907f217bd50883b114dde39f7322d3e1a')
clinic=article(6425791,'06bd3f320e66a4a1c6dfb7e2647a7705be4fba17e4e75fd4844ba69361304d40')
study='10.1016/j.ajp.2018.05.024'
assert study in text(review.find(".//ref[@id='B63']"))
assert study in text(clinic.find(".//ref[@id='ref24']"))
def order(values):
    names=['physical restraint','chemical restraint','ect','seclusion','involuntary']
    return [x for v,x in sorted(zip(values,names),reverse=True)]

def check_order(root,token,expected):
    p=next(text(p) for p in root.iter('p') if token in text(p))
    tail=p.split(token,1)[1].replace('electroconvulsive therapy','ect')
    for term in expected:
        tail=tail.split(term,1)[1]
    print(expected)
check_order(clinic,'previous study by our group on restraint use',order([480,425,306,444,451]))
check_order(review,'at admission and discharge, physical'.removesuffix('physical'),order([227,214,148,202,215]))
assert '18569683' in text(review.find(".//ref[@id='B37']"))
row=next(text(x) for x in review.iter('tr') if 'wallsten et al. 2008' in text(x))
assert '98 reported non-restrained' in row and '42% false positive and 4% false negative' in row
tp,fn,tn,fp=11,15-11,92,100-92
assert tp+fn+tn+fp==115 and tn+fn==96 and tp+fp==19
print('FPR FNR FDR FOR',fp/(fp+tn),fn/(fn+tp),fp/(fp+tp),fn/(fn+tn))

def norm(s):
    return re.sub('[^a-z0-9]','',s.lower())
targets=[study,'29857265','Restraint prevalence and perceived coercion',
         '30992609','Clinician attitude and perspective on the use of coercive measures',
         '31404294','Effects of seclusion and restraint in adult psychiatry']
for root in [review,clinic]:
    targets += [root.find(".//article-id[@pub-id-type='doi']").text]
for i,digest in [
    (10096214,'cc8dd0d314e443696d8b01e820e12e0991ba12cf4ea90a822a9449d9d833fee3'),
    (10096211,'c9b2863f1cd3d170be41065752097a3b73de85f9b7e703b38d3336d9a3d9677c'),
    (6482694,'d5defc58ea9da3cf51a23635b891389bc53b93cd4e6c3031bba21bcb75c55448')]:
    root=article(i,digest)
    refs=root.findall('.//ref')
    assert refs
    hits=[(r.get('id'),t) for r in refs for t in targets if norm(t) in norm(text(r))]
    print(i,len(refs),hits)
