"""Cochrane CD014722.pub2. Pin XML and PDF and compare continuous effects."""
from urllib.request import urlopen
from hashlib import sha256
from math import sqrt
import re, xml.etree.ElementTree as ET
import pymupdf

def get(ext,digest):
    b=urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC10594594.1/PMC10594594.1.'+ext,timeout=60).read()
    assert sha256(b).hexdigest()==digest
    return b

root=ET.fromstring(get('xml','9f85d827f6473df308d10ebd62b2833af4cbe97d1e2597135c23c0f43a28261b'))
pdf=pymupdf.open(stream=get('pdf','a0032c5b053232b9bf4ae4825fc0afaf6b1eba89c8f6a92204af1084b3d81a99'),filetype='pdf')
def norm(r):
    return ' '.join(' '.join(r.itertext()).replace('−','-').replace('‐','-').split())

# Match on population/intervention comparison, outcome and time only.
bykey={}
for row in root.iter('tr'):
    c=[norm(x) for x in row]
    if len(c)!=5 or '0-1 months' not in c[0] or 'Mean Difference' not in c[3]:continue
    label,outcome=c[0].split()[:2]
    key=(label.split('.')[0],outcome)
    assert key not in bykey
    bykey[key]=(label,int(c[1]),int(c[2]),'SMD' if c[3].startswith('Std.') else 'MD',
                tuple(map(float,re.findall(r'-?\d+\.\d+',c[4]))))
alerts={}
seen=set()
for i in range(1,7):
    table=root.find(f".//table-wrap[@id='CD014722-tbl-{i:04}']")
    for row in table.iter('tr'):
        c=[norm(x) for x in row]
        if len(c)!=7 or not c[2].startswith(('SMD ','MD ')):continue
        label,k,n,unit,ref=bykey[str(i),c[0].split()[0]]
        assert label not in seen
        seen.add(label)
        assert [n,k]==list(map(int,re.findall(r'\d+',c[4])))[:2]
        signed=tuple(float(x)*(-1 if direction=='lower' else 1)
                     for x,direction in re.findall(r'(\d+(?:\.\d+)?)(?: SD)?(?: (lower|higher))?',c[2]))
        assert len(ref)==len(signed)==3
        assert signed[1:]==ref[1:]
        issues=[]
        if c[2].split()[0]!=unit or (unit=='MD' and ' SD ' in c[2]):issues.append('unit')
        if signed[0]!=ref[0]:issues.append('estimate')
        if issues:alerts[label]=(issues,ref)
        print(label,c[2].split()[0],signed,unit,ref,issues)
print('checked',len(seen),'alerts',len(alerts))
assert len(seen)==27
assert set(alerts)=={'4.6','4.8','5.1','5.2','6.3','6.11'}

# Read arm data from the forest plots. Random effects reduce to inverse
# variance pooling here because Q is below df in the two multi-trial plots.
for label,page in zip(['4.6','4.8','5.1','5.2','6.3','6.11'],[470,471,474,475,480,484]):
    t=' '.join(pdf[page-1].get_text().split()).split('Analysis '+label+'.')[1]
    parts=re.findall(r'Mean ([-.\d ]+) SD ([.\d ]+) Total ([\d ]+)',t.split('Weight')[0])
    assert len(parts)==2
    a,b=[list(zip(*(map(float,x.split()) for x in part))) for part in parts]
    assert len(a)==len(b)==(2 if label.startswith('6.') else 1)
    raw=[]; std=[]
    for (x,s,n),(y,u,m) in zip(a,b):
        raw.append((x-y,s*s/n+u*u/m))
        g=(1-3/(4*(n+m)-9))*(x-y)/sqrt(((n-1)*s*s+(m-1)*u*u)/(n+m-2))
        std.append((g,1/n+1/m+g*g/(2*(n+m-3.94))))
    def pool(rows):
        v=1/sum(1/w for d,w in rows)
        mu=v*sum(d/w for d,w in rows)
        assert sum((d-mu)**2/w for d,w in rows)<=len(rows)-1+1e-9
        return tuple(round(x,2) for x in (mu,mu-1.96*sqrt(v),mu+1.96*sqrt(v)))
    print(label,pool(raw),pool(std))
    assert pool(raw)==alerts[label][1]
