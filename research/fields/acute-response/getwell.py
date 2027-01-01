"""Source-pinned comparison of two reports linked to NCT02801513."""
from correction_links import rows
import hashlib, math, json, subprocess
import xml.etree.ElementTree as ET
from urllib.request import urlopen
import pymupdf

def fetch(url,sha):
    data=subprocess.check_output(['curl','-fsSL','--max-time','60',url])
    assert hashlib.sha256(data).hexdigest()==sha
    return data
def plain(s):
    return ' '.join(s.split())

xml=fetch('https://pmc-oa-opendata.s3.amazonaws.com/PMC5709439.1/PMC5709439.1.xml',
          '8db6c2b68de1dd7b356bab9b35bf5f4cd3e9e105a7723f9dc492261d3aee04b2')
root=ET.fromstring(xml)
body=plain(''.join(root.itertext()))
table=plain(' '.join(list(root.iter('table-wrap'))[4].itertext()))
assert '26.1 (6.4) 10.0 (6.8) 28.2 (6.5) 19.4 (9.0)' in table
assert 'Twenty-four of the 36' in body and '22 of the 32' in body and 'F(1, 44) = 6.3' in body
pdf=fetch('https://kclpure.kcl.ac.uk/ws/portalfiles/portal/80069851/Brief_training_in_mindfulness_WINNEBECK_Publishedonline12October2017_GREEN_AAM_CC_BY_NC_ND_.pdf',
          '8201b95e3ff1cc6f86491997ab4eaf7b14d7941e2083ce11e6f37f8e563c917a')
with pymupdf.open(stream=pdf,filetype='pdf') as doc:
    text=plain(' '.join(p.get_text() for p in doc))
assert '27.1 (7.2) 9.7 (6.1) 28.5 (6.7) 19.2 (6.1)' in text
assert 'n=36 participants allocated to MBI' in text and 'n=32 participant allocated to the control' in text
assert 'NCT02801513' in body and 'NCT02801513' in text
trial=json.load(urlopen('https://clinicaltrials.gov/api/v2/studies/NCT02801513',timeout=45))
assert trial['protocolSection']['designModule']['enrollmentInfo']=={'count':74,'type':'ACTUAL'}
data=rows()
def check(label,doi,stats):
    r,=[r for r in data if r['study']==label]
    assert doi in r['full_ref'] and r['instrument']=='bdi-2'
    def val(k):return float(r[k].replace(',','.'))
    assert [val(k+'_arm'+j) for k in ['rand','n'] for j in '12']==[38,36,36,32]
    assert [val(k+'_arm'+j) for j in '12' for k in ['mean','sd']]==stats
    g,se=effect(*stats,36,32)
    assert abs(g-val('.g'))<1e-12 and abs(se-val('.g_se'))<1e-12
    print(label,g,se)
    return se
def effect(a,s,b,t,n,m):
    d=(b-a)/math.sqrt(((n-1)*s*s+(m-1)*t*t)/(n+m-2))
    return d*(1-3/(4*(n+m)-9)),math.sqrt(1/n+1/m+d*d/(2*(n+m)))
stats=[10,6.8,19.4,9]
se=check('Fissler, 2016','10.3758/s13415-017-0540-x',stats)
check('Winnebeck, 2017','10.1016/j.brat.2017.10.005',[9.7,6.1,19.2,6.1])
g2,se2=effect(*stats,24,22)
print('subset sensitivity g, SE, stored/recomputed precision',g2,se2,(se2/se)**2)
print('minimum full SD, maximum subset N',8.95*math.sqrt(21/31),1+31*615**2//895**2)
