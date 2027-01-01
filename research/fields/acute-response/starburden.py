"""STAR*D level two. Python 3.11+ and SciPy. Optional cache directory."""
from hashlib import sha256
from math import sqrt
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import sys
from scipy.stats import t

cache=next((Path(x) for x in sys.argv[1:] if x!='--cites'),None)
base='https://pmc-oa-opendata.s3.amazonaws.com/PMC4140511.1/PMC4140511.1.'
def source(local,ext,pin):
    data=(cache/local).read_bytes() if cache else urlopen(base+ext,timeout=60).read()
    assert sha256(data).hexdigest()==pin
    return data
source('cohen.pdf','pdf','55d1d59a67ab90d0d85f47addb287cde059ab3c6a4df8c59f695572eb95e226f')
a=ET.fromstring(source('PMC4140511.1','xml','d59006da2aa49a1b84b2601c3762dd4d3dddb0a11fe949150c4f799082817b1d'))
def text(x):return ' '.join(' '.join(x.itertext()).split())
def rows(tab):return [[text(c) for c in row] for row in tab.iter('tr')]
_,two,three=list(a.iter('table-wrap'))
assert 'Paired t test' in text(three) and 'standard deviation' in text(three)
assert '0.01 significance level' in text(a) and 'For both remitters and nonremitters' in text(a)
data=rows(three)[2:9]
def paired(n,m,sd):
    return 2*t.sf(abs(m)*sqrt(n)/sd,n-1)
def change(row,k):
    m,sd=row[k+3].replace('(','').replace(')','').split()
    assert row[k+4]=='<0.0001'
    return int(row[k]),float(m),float(sd)
for k in (1,6,11):
    results=[]
    for row in data:
        n,m,sd=change(row,k)
        p=paired(n,m,sd)
        low=paired(n,abs(m)+.005,sd-.005)
        high=paired(n,abs(m)-.005,sd+.005)
        results.append((low,high))
        print(row[0],n,m,sd,'%.8g [%.8g, %.8g]'%(p,low,high))
    print('incompatible, even one-sided, above .01:',sum(l>=.0001 for l,h in results),
          sum(l/2>=.0001 for l,h in results),sum(l>=.01 for l,h in results))
for row in data:
    n,m,s=change(row,1)
    x,u,v=change(row,6)
    y,w,z=change(row,11)
    assert n==x+y
    assert abs(m-(x*u+y*w)/n)<=.0100001
    # Exact sample variance decomposition. Bound each term under rounding.
    def combined(delta):
        return sqrt(((x-1)*(v+delta)**2+(y-1)*(z+delta)**2+x*y/n*(abs(u-w)+2*delta)**2)/(n-1))
    if combined(-.005)>s+.005 or combined(.005)<s-.005:
        raise AssertionError(row[0])
for j in range(3):
    row=data[j]
    q,w=rows(two)[j+1],rows(two)[j+10]
    assert q[0]==w[0]==row[0] and q[1]==w[1]==row[1]
    print(row[0],row[1],row[6],round(100*int(row[6])/int(row[1]),1),q[3],w[3])

# Independent check of the two-sided tails via the incomplete beta identity.
from scipy.special import betainc
for k,expected in [(1,0),(6,0),(11,5)]:
    failures=0
    for row in data:
        n,m,sd=change(row,k)
        df=n-1
        v=n*m*m/(sd*sd)
        assert abs(betainc(df/2,.5,df/(df+v))-paired(n,m,sd))<1e-11
        failures+=paired(n,abs(m)+.005,sd-.005)/2>=.0001
    assert failures==expected

# Paper-level check of original randomised comparison.
import json
url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:16554525%20AND%20SRC:MED&resultType=core&format=json'
buf=(cache/'switch.json').read_bytes() if cache else urlopen(url,timeout=45).read()
abstract=json.loads(buf)['resultList']['result'][0]['abstractText']
assert sha256(abstract.encode()).hexdigest()=='e4337b178ff750e3ad81fbd4df3028ff2fdf28dba018adb585a0453d881e96e5'
assert all(s in abstract for s in ['21.3 percent and 25.5','17.6 percent and 26.6','24.8 percent and 25.0','did not differ significantly'])

# Fixed citing set. PMC version, XML hash, reference ID, direct paragraph count.
pins="""PMC13276756.1 3e893b0e6d10ec70f0b03d977f643bd83c810addae2f639896817ff356d07949 ref21 1
PMC13396405.1 9102df379fde4fbe0162db3a268a9d78120bbbb88710f0302b9cc36d87ba8f1a CR2 1
PMC12882801.1 2c0f482d4506356c747f6511dd852c6bec5dee4cb6e7b999fa38aecabd968b2d jclp70073-bib-0023 1
PMC10661948.1 00c3504d84402672c19bf3b5b7b094ba89ca496201de75c85fb6d40cc58196c5 ref18 1
PMC10522733.1 03a70a496fdb45f1170481cc6541b6ddcd26a6dd240727198af52d3baeb6e7fe CR26 1
PMC10251318.1 9eba7a1690873d897892e0dc2274c23a2567579c3c11da0cabd4f41c471c2cb2 CR15 1
PMC10157014.1 1cdec4aa60893d3a29348ca100dcbb70b478b57bba96ccf79df7262d0e41c80f ref14 1
PMC10175610.1 359397d0cb07a403ddf2f6f4c21b58fa47c2458117e43534e26e92da7abbc2e4 ref75 1
PMC9845760.1 5b17714135124539e68161c9aafd65b600b49f0760b20787df10cf363e37bae9 B5 1
PMC9441174.1 79e97d795d3e8c3fc2e807319fcf4f707fb55d2ca40c7a2469f07088f5fb20df cit0040 1
PMC9375568.1 c66f93c207897921d5fa0fa7e637eef6702030583dd08dabedbbcbff69d22f02 cit0063 1
PMC9215037.1 6314c60817f256e8d9fa0fe4cd71947508f5a1ac2c7a0f715a84047a85db46ac CR11 1
PMC8981644.1 143b73c3a7ad3f4ed684018e7a2f16469521643fc657d7b79a2aae3e0e4463a6 CR30 1
PMC8959350.1 f430a2cb5ba3f9ba29820efee65d942bbecd045dd9d4890672d916b00a40d1d3 B74 1
PMC8476086.1 623bdde4cecc92c9abb78120c3b6e4ff54b8e8f11faf8972b7911e068280154c cit0013 1
PMC8672917.1 c01eab9851e78822b33a2b1561d57191cf40c3af1ed5886981530eb731c5c209 R33 1
PMC6698581.1 04de8a33ccbdf6ff61e715f229d5b44879f581a7a006459cfbc7fbe41c7445e9 CIT0053 1
PMC6206859.1 75882a1aefb1ec9dd3b4f0f17b26c4b8aef3ea612a4377e7b89e5a39b965201e CR33 1
PMC6097511.1 74d8a76718bdc7589fc59f3b31865864063500d8843de8d9416f013b1be1e8cf b42-ndt-14-2087 1
PMC5870247.1 e48f4d62925008d5554ea5ceb6ae8f30a2f9aa4ce18c6ac097ff989b8be33748 CR54 0
PMC6601341.1 ab232b50d81f0636a074112f964a54654dbcaccfb3dd1f3620f6f20c93045fbb R4 1"""
assert '≥70.47' in text(two)
assert [s for s in range(14,71) if 67 < (s-14)*100/56 < 70.47]==[52,53]
if '--cites' in sys.argv[1:]:
    for line in pins.splitlines():
        name,digest,ref,num=line.split()
        file=cache/name if cache else None
        content=file.read_bytes() if file and file.exists() else urlopen(
            f'https://pmc-oa-opendata.s3.amazonaws.com/{name}/{name}.xml',timeout=45).read()
        assert sha256(content).hexdigest()==digest
        doc=ET.fromstring(content)
        target,=[x for x in doc.iter('ref') if x.get('id')==ref]
        assert any(z in text(target).lower() for z in ['25152656','16.2/rcohen','patient-reported outcomes before and after treatment','patient reported outcomes before and after treatment'])
        paragraphs=[p for p in doc.iter('p') if any(x.get('rid')==ref for x in p.iter('xref'))]
        assert len(paragraphs)==int(num)
        if name=='PMC13276756.1':
            assert 'community average (67)' in text(paragraphs[0])
        print(name,len(paragraphs),[term for term in ['nonremit','non-remit','ibi-d','0.0001'] if any(term in text(p).lower() for p in paragraphs)])
