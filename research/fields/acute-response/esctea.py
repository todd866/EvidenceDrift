"""Yin et al. Figure 5 and S11. Requires PyMuPDF and sibling esc4111.py."""
from contextlib import redirect_stdout
from io import StringIO
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import sys

with redirect_stdout(StringIO()):
    from esc4111 import raw, fixed, pool, short

def pin(local,path,digest):
    url=path if path.startswith("https://") else 'https://pmc-oa-opendata.s3.amazonaws.com/'+path
    buf=(Path(sys.argv[1])/local).read_bytes() if sys.argv[1:] else urlopen(url,timeout=45).read()
    assert sha256(buf).hexdigest()==digest
    return buf

doc=pin('yin.doc','PMC10675869.1/12888_2023_5382_MOESM1_ESM.doc',
        'b682ffa83a149772128c3ece9541ba9b6bc472c02e38195a29faff87c27f4839')
assert doc.count(b'\x89PNG')==14
import pymupdf
fig='12888_2023_5382_Fig5_HTML.jpg'
pin(fig,'PMC10675869.1/'+fig,'10cfe4f6ecf684a8d64c0317f773dd0f21b64ecc6fea44fe7678cac10c7f4d72')
row,=[[ ''.join(c.itertext()) for c in r] for r in ET.fromstring(raw).iter('tr')
      if 'Corruble' in ''.join(r.itertext())]
assert row[2]=='160/164' and row[4]=='12' and row[5].startswith('Esc/') and row[-1]=='20/164/23/160'

def page(buf,n):
    with pymupdf.open(stream=buf,filetype='pdf') as d:
        return ' '.join(d[n-1].get_text().split())

c=pin('corr063.pdf','https://www.clinicaltrialsregister.eu/ctr-search/rest/download/result/attachment/2006-006540-54/1/1283',
      '8848b1a76cd20488a21dd4cd9452d3f08b6916ec7d56ca97309b73212094c6f3')
u=pin('ud083.pdf','https://www.clinicaltrialsregister.eu/ctr-search/rest/download/result/attachment/2010-023576-10/1/5393',
      '133f54d0610a40d7000fc89c4515b8ecffddb9a44c3b949b92e473f1f1fa057b')
for phrase in ['Agomelatine Escitalopram Whole population W0-W12 Included (randomised) n 164 160',
               'Safety Set n (%) 163 (99.4) 160 (100.0)','Withdrawn n (%) 19 (11.6) 22 (13.8)',
               'Adverse event n (%) 4 (2.4) 13 (8.1)']:
    assert phrase in page(c,5),phrase
assert ('W0-W12/Wend period in the Safety Set, the percentage of patients who reported at least one '
        'emergent adverse event was lower in the agomelatine group than in the escitalopram group '
        '(63.8% versus 70.0%)') in page(c,10)
assert ('Agomelatine (N = 144) Escitalopram (N = 141) During the 13-week treatment period Patients '
        'having reported at least one emergent adverse event n (%) 44 (30.6) 55 (39.0)') in page(u,10)
for n,tenths,count in [(163,638,104),(160,700,112)]:
    assert [x for x in range(n+1) if abs(2000*x-2*tenths*n)<=n]==[count]

# Manual plot readings, escitalopram people/total then comparator people/total.
# S11 excludes the non-estimable double-empty Soares row here.
ssri=[
 ("Burke",201,244,108,125),("Colonna",110,175,131,182),("Lepola",108,155,104,160),
 ("Moore",21,142,25,152),("Ou",33,115,35,117),("SCT02",99,125,100,123),
 ("Yevtushenko",7,109,19,110),("Kasper",88,173,93,164),("Kennedy",77,98,85,99),
 ("Mao",55,123,55,117),("SCT09",11,16,10,14),("Boulenger",153,229,162,225),
 ("Kishi",26,43,29,45),("Alexopoulos",109,134,124,137),("Ventura",89,104,94,108)]
new=[
 ("Clayton926",113,143,109,135),("Clayton927",111,138,117,141),("SCT35",86,131,101,134),
 ("Khan",118,137,111,133),("Nierenberg",222,274,234,273),("Wade",111,143,113,151),
 ("Bielski",67,98,85,100),("Montgomery",98,146,102,143),("Corruble",23,164,19,160),
 ("Udristoiu",56,143,44,144),("Kumar",3,26,5,26)]

def report(label,data):
    totals=[sum(r[i] for r in data) for i in range(1,5)]
    q=round(pool(data)[4],2)
    print(label,totals,short(fixed(data),5),q)
    return totals,q

assert report('Fig5',ssri)==([1187,1985,1174,1878],11.21)
assert report('S11',new)==([1008,1543,1040,1540],14.18)
assert [r[0] for r in new[8:10]]==['Corruble','Udristoiu']
one=new[:8]+[('Corruble',112,160,104,163)]+new[9:]
both=one[:9]+[('Udristoiu',55,141,44,144)]+one[10:]
for label,data in [('printed',new),('12 weeks',one),('mixed windows',both)]:
    if data is not new:
        report(label,data)
    report('agomelatine '+label,data[8:10])
