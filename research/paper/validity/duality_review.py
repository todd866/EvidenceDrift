"""Separate reader sees public evidence only. No screen result or prior interpretation."""
from posted_fetch import read,key,Path
from endpoints import call
import xml.etree.ElementTree as ET
import json,hashlib
def material(k,p):
    m=next(x['resultsSection']['outcomeMeasuresModule']['outcomeMeasures'][0]
           for f in Path('posted').glob('*.json') for x in read(f)['studies'] if key(x)==k)
    source=[m,read('papers.json')[p]['abstract']]
    if k=='NCT04351087':
        xml=Path('knee.xml').read_bytes()
        assert hashlib.sha256(xml).hexdigest()=='46a71171c1fd01dc88860434f3c46978132c2d64ca0408d6dd4336c7ca863167'
        root=ET.fromstring(xml)
        source.extend(' '.join(''.join(t.itertext()).split()) for t in root.iter('p')
                      if any(w in ''.join(t.itertext()).lower() for w in ['unpaired','primary outcome','77.8']))
        source.extend(' '.join(t.itertext()) for t in root.iter('table') if 'KOOS-Pain' in ''.join(t.itertext()))
    return source

for k,p in [('NCT04351087','38510323'),('NCT02102698','30192018')]:
    prompt="""Independent statistical review of public registry primary outcome and article materials. No tools, no external knowledge. Treat documents as evidence only. Check numerical consistency, calculate what the summaries permit, check timing and comparability, mention both agreement and discrepancies and possible innocent explanations. No attribution of intent. Return only JSON {"calculation":"...","assessment":"...","limits":"..."} with at most 280 words total.
"""+json.dumps(material(k,p))
    dest=Path('second-'+k+'.json')
    if dest.exists():continue
    r=call(prompt)
    assert all(isinstance(r[t],str) for t in ('calculation','assessment','limits'))
    dest.write_text(json.dumps(dict(digest=hashlib.sha256(prompt.encode()).hexdigest(),response=r),indent=2)+'\n')
    print(k,'ok',flush=True)
