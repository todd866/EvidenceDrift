"""Link public Cochrane SMD abstract tuples to numeric analysis rows.
Run next to smdscreen.py. Sources are read into memory, aggregate output only.
"""
from collections import Counter
from hashlib import sha256
import json,re
from urllib.parse import urlencode
from urllib.request import urlopen
import xml.etree.ElementTree as E
import smdscreen as s
assert sha256(open(s.__file__,'rb').read()).hexdigest()=='7e2e81f0072b4a3b94376210c2797a886373cf24621d0b9b234d2f573d3759e6'

q='SRC:MED AND JOURNAL:"Cochrane Database Syst Rev" AND OPEN_ACCESS:Y AND ABSTRACT:SMD AND FIRST_PDATE:[2000-01-01 TO 2025-12-31]'

def norm(row):return ' '.join(' '.join(row.itertext()).replace('−','-').replace('‐','-').split())
def tables(root):
    for row in root.iter('tr'):
        t=norm(row)
        m=re.search(r'\b(\d+) (?:Mean Difference|Std\. Mean Difference|Standardised mean difference|SMD) [^\[]*?(-?\d+\.\d+) \[(-?\d+\.\d+), (-?\d+\.\d+)\]',t,re.I)
        if m:yield (int(m[1]),*[round(float(v)*100) for v in m.groups()[1:]],t)

def classify(key,candidates):
    matches=[t for t in candidates if t[:4]==key]
    if matches:
        types={'MD' if ' Mean Difference (' in t[4] and 'Std.' not in t[4] else 'SMD' for t in matches}
        return '/'.join(sorted(types))
    if any(t[1:4]==key[1:] for t in candidates):return 'count'
    if any(t[0]==key[0] and t[2:4]==key[2:] for t in candidates):return 'estimate'
    return 'unlinked'

def audit(result,read):
    meta=result['resultList']['result']
    assert result['hitCount']==len(meta)
    data=[(a['id'],a.get('doi'),a['title'],a['abstractText']) for a in meta]
    rows=list(s.scan(data))
    print('records, matched records, tuples',len(meta),len(set(x[0] for x in rows)),len(rows))
    out=[]
    for a in meta:
        p=a['id']
        keys=[tuple(x[1:5]) for x in rows if x[0]==p]
        if not keys:continue
        root=E.fromstring(read(a))
        candidates=list(tables(root))
        for key in keys:
            label=classify(key,candidates)
            flagged=any(s.flags(*key))
            out.append((p,*key,label,flagged))
            if label not in ['SMD','unlinked']:print(p,key,label,flagged)
        if p=='37873968':
            assert any('6.11 Distress/PTSD' in t[-1] and t[:4]==(448,24,-128,176) for t in candidates)
            assert any('higher severity' in norm(t) and '0.24 SD higher' in norm(t)
                       and 'reduce distress/PTSD' in norm(t) for t in root.iter('tr'))
    print(Counter((x[-2],x[-1]) for x in out))
    digest=sha256(json.dumps(sorted(out)).encode()).hexdigest()
    print(digest)
    if digest!='15482a46d2b6762de668522d8e2d49df8e480ff93564df42017fe82387f5aac2':
        print('Extraction differs from snapshot. Inspect versions and matches.')

if __name__=='__main__':
    def get(a):
        stem=a['pmcid']+'.1'
        return urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/{stem}/{stem}.xml',timeout=45).read()
    params=urlencode(dict(query=q,format='json',pageSize=1000,resultType='core'))
    result=json.load(urlopen('https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+params,timeout=60))
    audit(result,get)
