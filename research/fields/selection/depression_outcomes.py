"""Audit the grid of possible raw participant percentages in DEPLINK."""
from contextlib import redirect_stdout
import io
with redirect_stdout(io.StringIO()):
    import deplink as base
from deplink import collections,hashlib,json,root,studies,sys,time,urllib
assert hashlib.sha256(json.dumps(studies,sort_keys=True).encode()).hexdigest()=='61aea39003a736d38edcd70bbdb5fc7b43d88a8b226ee0ada37758ae61fd8ea7'
def eligible(s):
    p=s['protocolSection']
    st=p['statusModule']
    d=p['designModule']
    date=st.get('resultsFirstPostDateStruct',{}).get('date')
    return (st['overallStatus']=='COMPLETED' and d.get('studyType')=='INTERVENTIONAL'
            and d.get('designInfo',{}).get('allocation')=='RANDOMIZED'
            and date and int(date[:4])<=2023)
ids=sorted(i for i,s in studies.items() if eligible(s))
assert len(ids)==601
out={}
for j in range(0,len(ids),40):
    block=ids[j:j+40]
    url='https://clinicaltrials.gov/api/v2/studies?pageSize=100&filter.ids='+','.join(block)+'&fields=NCTId,OutcomeMeasuresModule'
    cache=root/(hashlib.sha256(url.encode()).hexdigest()+'.json')
    if not cache.exists() and '--collect' in sys.argv:
        with urllib.request.urlopen(url,timeout=60) as response:
            data=json.load(response)
        assert len(data['studies'])==len(block)
        cache.write_text(json.dumps(data,sort_keys=True))
        time.sleep(.6)
    for s in json.loads(cache.read_text())['studies']:
        i=s['protocolSection']['identificationModule']['nctId']
        assert i in block and i not in out
        out[i]=s.get('resultsSection',{}).get('outcomeMeasuresModule',{}).get('outcomeMeasures',[])
assert set(out)==set(ids)
print('snapshot',hashlib.sha256(json.dumps(out,sort_keys=True).encode()).hexdigest())
