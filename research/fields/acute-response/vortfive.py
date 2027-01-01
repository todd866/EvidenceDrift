"""Check the review's citation graph. Standard library and curl."""
from collections import defaultdict
from hashlib import sha256
import json
import re
from subprocess import check_output
from urllib.parse import urlencode
from xml.etree import ElementTree as ET

def get(url):
    return check_output(['curl','-fsSL','--retry','2','--max-time','50',url])

def paper(n,h):
    data=get(f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{n}.1/PMC{n}.1.xml')
    assert sha256(data).hexdigest()==h
    return ET.fromstring(data)

def flat(el):
    return ' '.join(' '.join(el.itertext()).split())

a=paper(10816732,'1cb260e566088b593b9f17318df3c9fa4bccb06995414e9389d95141861e9616')
paragraph,=[p for p in a.find('body').iter('p') if 'superior in mood symptom reduction' in flat(p)]
targets={x.get('rid') for x in paragraph.iter('xref')}
pmids={43:29554497,44:25087600,45:31990207,46:37227402,47:29689693,
       51:25687662,53:25650503,63:23252878}
for i,pmid in pmids.items():
    ref,=[r for r in a.iter('ref') if r.get('id','').startswith(f'B{i}-')]
    assert ref.get('id') in targets and str(pmid) in flat(ref)
q='EXT_ID:('+' OR '.join(map(str,pmids.values()))+') AND SRC:MED'
url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urlencode(
    {'query':q,'format':'json','resultType':'core'})
records=json.loads(get(url))['resultList']['result']
abstract={int(x['id']):' '.join(re.sub('<[^>]+>',' ',x['abstractText']).split()) for x in records}
texts={i:abstract[n] for i,n in pmids.items()}
texts[44]=flat(paper(4265248,'f18d7c4e6ecf6f225d59c090dd052073f891c1fadcab5b376c218a7542d1ae11'))
texts[51]=flat(paper(4839526,'5cc537947b0af18a0024c874a2cbb1e0918317d45ceee9ca9d61ca199d111e6f'))
edges=defaultdict(list)
for i in [43,44,45,46,47,51,53]:
    trial,=set(re.findall(r'NCT[0-9]{8}',texts[i]))
    edges[trial].append(i)
print(dict(edges))
assert sorted(edges.values())==[[43,44],[45,53],[46],[47,51]]
assert 'duloxetine 30 mg/day' in flat(paragraph) and 'duloxetine 60 mg' in texts[63]
for i,marker in [(44,'−2.2 (95% CI: −3.5 to −0.8'),(45,'Mood and Tolerability'),
                 (46,'-1.61 to 0.67'),(47,'dual response'),(53,'-3.0 to 0.6')]:
    assert marker in texts[i],i
# Check the direct cognition comparison separately from both placebo contrasts.
study=json.loads(get('https://clinicaltrials.gov/api/v2/studies/NCT01564862'))
rows=study['resultsSection']['outcomeMeasuresModule']['outcomeMeasures']
dsst,=[r for r in rows if 'DSST' in r['title']]
assert [g['title'].split()[0] for g in dsst['groups']]==['Vortioxetine','Duloxetine','Placebo']
for x in dsst['analyses']:
    print(x['groupIds'],x['paramValue'],x['pValue'])
assert any(x['groupIds']==['OG000','OG001'] and x['pValue']=='0.460' for x in dsst['analyses'])
