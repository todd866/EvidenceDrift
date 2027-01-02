"""EAU March 2026, pages 26, 40, 178. PyMuPDF and Python 3.11+."""
import hashlib,json,re,xml.etree.ElementTree as E
from urllib.request import urlopen
import pymupdf
def get(url,pin):
    data=urlopen(url,timeout=60).read()
    assert hashlib.sha256(data).hexdigest()==pin
    return data
pdf=get('https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-EANM-ESTRO-ESUR-ISUP-SIOG-Guidelines-on-Prostate-Cancer-2026_2026-06-26-075609_mnhn.pdf',
        '8ff442aeacc8ade92082be87a21d4b1bb31a2765a7adb0f09aa94719db002f22')
d=pymupdf.open(stream=pdf,filetype='pdf')
def page(i):return ' '.join(d[i-1].get_text().split())
assert 'omitted more than half of csPCa' in page(26)
assert '174. Hugosson' in page(178) and '39321360' in page(178).split('174. Hugosson')[1].split('175.')[0]
url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39321360%20AND%20SRC:MED&format=json&resultType=core'
r=json.load(urlopen(url,timeout=30))['resultList']['result'][0]
assert r['doi'].lower()=='10.1056/nejmoa2406050'
abstract=r['abstractText']
assert 'more than half of diagnoses of clinically insignificant prostate cancer' in abstract
assert '0.43' in abstract and '0.84' in abstract
# Read compiled counts, excluding percentages.
block=page(40).split('Compiled totals of csPCa risk')[1].split('Risk-adapted matrix')[0]
cells=[tuple(map(int,x)) for x in re.findall(r'\((\d+)/(\d+)\)',block)]
assert len(cells)==20 and '678/2199' in page(40)
assert cells[12]==(144,286) and cells[16]==(73,674)
assert sum(n for _,n in cells[11:15])==1124 and cells[10]==(687,1106)
assert cells[17][1]-cells[2][1]-cells[7][1]==268
get('https://pmc-oa-opendata.s3.amazonaws.com/PMC7894174.1/BJU-127-175-g002.jpg',
    '22d08544c628eaa6f3a54763e2f154dbbeb7420b6e2c2f50ddeee08c033cc177')
# Manual source image, four intermediate-low PI-RADS 4-5 cells.
assert (60+27+42+15,115+42+73+38)==(144,268)
cells[12]=(144,268)
root=E.fromstring(get('https://pmc-oa-opendata.s3.amazonaws.com/PMC11027333.1/PMC11027333.1.xml',
                      'b97442719d654eae68c02063dcd362d422f1d14da58a8cfe86071b61e8e53e3d'))
def text(x):return ' '.join(''.join(x.itertext()).split())
assert '897 men' in text(root) and 'considered to be negative for csPCa' in text(root)
rows=root.findall('.//table-wrap')[3].findall('.//tr')
v=[[tuple(map(int,re.match(r'(\d+)/(\d+)',text(c)).groups())) for c in row[1:]]
   for row in rows if len(row)==6 and '/' in text(row[1])]
def add(ps):return tuple(map(sum,zip(*ps)))
def check(a):
    assert len(a)==4 and all(add(row[1:])==row[0] for row in a)
    assert all(add(col[:3])==col[3] for col in zip(*a))
    neg,eq,high,allrow=a
    total,n=allrow[0]
    gated=total-high[0][0]
    for label,skip in [('MRI',neg[0]),('low',add(neg[1:4]+[eq[1]])),('high',add([neg[0]]+eq[1:4]))]:
        missed,deferred=skip
        print(label,'deferred',deferred,'all',(total-missed,total),'conditional',(gated-missed,gated))
    print('added',neg[4],'removed',eq[1])
check([cells[i:i+5] for i in range(0,20,5)])
check(v[1:]+v[:1])
