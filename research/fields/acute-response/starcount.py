"""Two STAR*D reports. Python 3.11+, beautifulsoup4. Optional cache directory."""
from bs4 import BeautifulSoup
from hashlib import sha256
from itertools import product
from math import comb, erfc, sqrt
from pathlib import Path
import sys
from urllib.request import urlopen
from xml.etree import ElementTree as ET

def read(name,url):
    return (Path(sys.argv[1])/name).read_bytes() if sys.argv[1:] else urlopen(url,timeout=50).read()
xml=read('PMC4267902.1','https://pmc-oa-opendata.s3.amazonaws.com/PMC4267902.1/PMC4267902.1.xml')
assert sha256(xml).hexdigest()=='2cf75182d7da14374fcc487ada0f1e5e7cb3bc95727bcc84e72c0f2e6c2303f3'
a=ET.fromstring(xml)
assert 'QIDS-SR score≤5' in ''.join(a.itertext())
q=[[' '.join(' '.join(c.itertext()).split()) for c in r] for t in list(a.iter('table-wrap'))[2:] for r in t.iter('tr')]
# Manual readings of Tables 3 and 4. Empty fields are unused p-values.
w=[['12-month f/u','414','60.1','49.0','<0.0001'],
   ['1','812','10.2','80.5','','1,468','4.7','15.3','',''],
   ['2','208','11.5','74.0','','541','4.4','15.7','',''],
   ['3','30','6.7','60.0','','160','4.4','8.8','',''],
   ['4','8','0','37.5','','48','2.1','12.5','',''],
   ['12-mo. f/u','192','74.7','76.8','','220','47.3','24.6','','']]
if sys.argv[1:]:
    html=read('func.html','https://pmc.ncbi.nlm.nih.gov/articles/PMC4907070/')
    s=BeautifulSoup(html,'html.parser')
    tabs=s.find_all('table')
    assert sha256('\n'.join(' '.join(t.stripped_strings) for t in tabs).encode()).hexdigest()=='c915518cfbab7f2992d7762d634c589afba1665df513b0346f9796b7fab724bf'
    assert 'QIDS-SR score less than 5' in ' '.join(s.stripped_strings)
    original=[[' '.join(c.stripped_strings) for c in r.find_all('td')] for t in tabs[2:] for r in t.find_all('tr')]
    assert all(any(len(r)==len(t) and all(not x or x==y for x,y in zip(r,t)) for t in original) for r in w)
    print('cached WSAS tables verified')
else:
    print('using manual WSAS transcription without cached HTML')
def count(n,t,dbl=False):
    # t in tenths of a percent, nearest half up. Optional intermediate hundredths.
    def rounded(x):
        if dbl:return ((20000*x+n)//(2*n)+5)//10
        return (2000*x+n)//(2*n)
    return [x for x in range(n+1) if rounded(x)==t]
def band(n,v):
    xs=count(n,v)
    return min(xs),max(xs)
def row(d,label):
    return [r for r in d if len(r)==10 and r[0]==label]
for level in '1234':
    assert [[r[1],r[5]] for r in row(q,level)]==[[row(w,level)[0][1],row(w,level)[0][5]]]*2
def data(r):
    return [int(r[i].replace(',','')) for i in [1,5]], [round(10*float(r[i])) for i in [2,3,6,7]]
normal,severe=map(data,row(q,'1'))
work=data(row(w,'1')[0])
assert normal[0]==severe[0]==work[0]==[812,1468]
for label,(_,vs) in zip(['normal','severe','work'],[normal,severe,work]):
    print(label,[band(n,v) for n,v in zip([812,812,1468,1468],vs)])
def one(n,t):
    x,=count(n,t)
    return x
qok=one(812,normal[1][1])
wok=one(812,work[1][1])
initial=one(812,severe[1][0])
print('severe to normal',initial+qok-812,min(initial,qok))
print('nonremitters leaving severe, lower bound',min(count(1468,severe[1][2]))-max(count(1468,severe[1][3])))
print('joint if aligned',qok+wok-812,min(qok,wok),'work only min',wok-qok)
q1,q2=map(data,row(q,'12-mo. f/u'))
w1=data(row(w,'12-mo. f/u')[0])
assert q1[0]==q2[0]==[193,221] and w1[0]==[192,220]
assert ['12-m. f/u','414','46.6','31.6','< 0.001','28.5','42.5','< 0.001'] in q
assert ['12-month f/u','414','60.1','49.0','<0.0001'] in w
def fits(groups,dbl=False):
    for n in range(1,414):
        cells=[]
        for (_,vs),totals in groups:
            sets=[count(k,v,dbl) for k,v in zip([n,n,414-n,414-n],vs)]
            for x,y,z,h in product(*sets):
                if x+z in count(414,totals[0],dbl) and y+h in count(414,totals[1],dbl):
                    cells.append((x,y,z,h))
                    break
            else:break
        else:yield n,cells
Q=[(q1,[466,316]),(q2,[285,425])]
W=[(w1,[601,490])]
for groups in [Q,W,Q+W]:
    for dbl in [False,True]:print('split',len(groups),dbl,list(fits(groups,dbl)))
assert list(fits(Q))==[(194,[(123,114,70,17),(28,26,90,150)])]
def paired(n,before,after,target):
    for method in ['exact','chi','corrected']:
        matches=[]
        for common in range(max(0,before+after-n),min(before,after)+1):
            x,y=before-common,after-common
            d=x+y
            if method=='exact':p=min(1,2*sum(comb(d,k) for k in range(min(x,y)+1))/2**d)
            else:p=erfc(max(0,abs(x-y)-(method=='corrected'))/sqrt(2*d))
            if abs(p-target)<.0005:matches.append((x,y,p))
        print(target,method,matches)
assert [r[4] for r in row(q,'12-mo. f/u')]==['0.260','0.860']
paired(194,123,114,.260)
paired(194,28,26,.860)
assert not list(fits(W))
assert list(fits(Q+W,True))==[(194,[(123,114,70,17),(28,26,90,150),(145,149,104,54)])]
for group in (normal,work):
    lo,hi=band(1468,group[1][3])
    missing=812-one(812,group[1][1])
    print('discordance',missing+lo,missing+hi)
