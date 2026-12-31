"""Resumable public reference and publication date acquisition."""
import hashlib,json,time,sys
from pathlib import Path

SEARCH=['Hypertension','Depression','Type 2 Diabetes','Breast Cancer','COVID-19']
CT='https://clinicaltrials.gov/api/v2/studies'
EPMC='https://www.ebi.ac.uk/europepmc/webservices/rest/search'


def get(url,q):
    import requests
    for i in range(4):
        r=None
        try:
            r=requests.get(url,params=q,timeout=45)
            r.raise_for_status()
            return r.json()
        except requests.RequestException:
            if i==3 or (r is not None and r.status_code in (400,403)):
                raise
            time.sleep(3*(i+1))


def cohort(term):
    q={'query.cond':term,'filter.advanced':'AREA[DesignAllocation]RANDOMIZED AND AREA[OverallStatus]COMPLETED AND AREA[CompletionDate]RANGE[01/01/2008,12/31/2022] AND AREA[ReferenceType]RESULT','countTotal':'true','pageSize':300,'fields':'NCTId,StartDate,ReferenceType,ReferencePMID,BriefTitle'}
    rows={}
    while True:
        d=get(CT,q)
        if not rows:
            total=d['totalCount']
        for row in d['studies']:
            p=row['protocolSection']
            k=p['identificationModule']['nctId']
            refs=p['referencesModule']['references']
            if k in rows or not any(x.get('type')=='RESULT' for x in refs):
                raise ValueError(k)
            rows[k]=p
        if not d.get('nextPageToken'):
            break
        q['pageToken']=d['nextPageToken']
        time.sleep(.6)
    if len(rows)!=total:
        raise ValueError('incomplete')
    return rows


def cache(path,fn):
    if not path.exists():
        raw=json.dumps(fn(),sort_keys=True,separators=(',',':'))
        with path.open('x') as f:
            f.write(raw)
        time.sleep(.45)
    return json.loads(path.read_bytes())


def dates(ids):
    d=get(EPMC,dict(query='SRC:MED AND EXT_ID:('+' OR '.join(ids)+')',format='json',pageSize=200))
    out={p['id']:p.get('firstPublicationDate','') for p in d['resultList']['result']}
    if not set(out)<=set(ids) or len(out)!=d['hitCount']:
        raise ValueError('unexpected PMID set')
    return out


def run(root):
    studies={}
    pmids=set()
    for i,t in enumerate(SEARCH):
        sub=cache(root/f'cl1_study{i}.json',lambda:cohort(t))
        print(t,len(sub),flush=True)
        studies[t]=sub
        for p in sub.values():
            pmids.update(x['pmid'] for x in p['referencesModule']['references']
                         if x.get('type') in ('RESULT','DERIVED') and x.get('pmid'))
    print('unique PMIDs',len(pmids),flush=True)
    ordered=sorted(pmids)
    pub={}
    for i in range(0,len(ordered),110):
        block=ordered[i:i+110]
        slug=hashlib.sha256(','.join(block).encode()).hexdigest()[:16]
        pub.update(cache(root/f'cl1_dates_{slug}.json',lambda:dates(block)))
        if i%1100==0:
            print('dates',len(pub),flush=True)
    raw=json.dumps([studies,pub],sort_keys=True,separators=(',',':')).encode()
    with (root/'cl1.json').open('xb') as f:
        f.write(raw)
    print(len(pub),len(raw),hashlib.sha256(raw).hexdigest())


if __name__=='__main__':
    run(Path(sys.argv[1]))
