"""Audit the indexing of linked publications, using the frozen DEPLINK cohort."""
from contextlib import redirect_stdout
import io,re,urllib.parse
with redirect_stdout(io.StringIO()):
    import deplink as base
from deplink import collections,hashlib,json,root,rows,studies,sys,time,trials,urllib
assert hashlib.sha256(json.dumps(studies,sort_keys=True).encode()).hexdigest()=='61aea39003a736d38edcd70bbdb5fc7b43d88a8b226ee0ada37758ae61fd8ea7'
papers=collections.defaultdict(set)
for r in rows('publications'):
    i=r['trial_id']
    if i not in studies or not r.get('pmid'):continue
    p=studies[i]['protocolSection']
    d=p['designModule']
    if (p['statusModule']['overallStatus']=='COMPLETED' and d.get('studyType')=='INTERVENTIONAL'
            and d.get('designInfo',{}).get('allocation')=='RANDOMIZED'):
        papers[i].add(str(r['pmid']))
ids=sorted(set.union(*papers.values()))
assert len(papers)==1169 and all(i.isdigit() for i in ids)
print(len(papers),len(ids),sum(map(len,papers.values())),flush=True)
meta={}
for j in range(0,len(ids),60):
    block=ids[j:j+60]
    q='SRC:MED AND ('+' OR '.join('EXT_ID:'+k for k in block)+')'
    url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urllib.parse.urlencode(
        dict(query=q,resultType='core',pageSize=100,format='json'))
    cache=root/(hashlib.sha256(url.encode()).hexdigest()+'.json')
    if not cache.exists() and '--collect' in sys.argv:
        with urllib.request.urlopen(url,timeout=50) as response:
            data=json.load(response)
        assert data['hitCount']==len(data['resultList']['result'])
        slim={r['id']:{k:r.get(k) for k in ['title','abstractText','pubTypeList','firstPublicationDate']}
              for r in data['resultList']['result']}
        cache.write_text(json.dumps(slim,sort_keys=True))
        time.sleep(.4)
    chunk=json.loads(cache.read_text())
    assert chunk.keys()<=set(block)
    meta.update(chunk)
print('retrieved',len(meta),hashlib.sha256(json.dumps(meta,sort_keys=True).encode()).hexdigest())
def flags(k):
    r=meta[k]
    types=(r['pubTypeList'] or {}).get('pubType',[])
    return (bool(re.search(r'\bprotocol\b|rationale and design|design and rationale',r['title'] or '',re.I)),
            'randomized controlled trial' in [x.lower() for x in types],
            bool(r['abstractText']))
print('missing',len(set(ids)-meta.keys()))
complete={i:s for i,s in papers.items() if s<=meta.keys()}
print('all indexed',len(complete))
for j in range(3):
    print(j,'any',sum(any(flags(k)[j] for k in s) for s in complete.values()),
          'all',sum(all(flags(k)[j] for k in s) for s in complete.values()))
print('bipolar',papers['NCT01429272'])
assert papers['NCT01429272']=={'22357572'}
