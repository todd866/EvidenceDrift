from pathlib import Path
import requests,hashlib,json,time,sys
URL='https://clinicaltrials.gov/api/v2/studies'
PARAMS={'query.cond':'Infertility','filter.advanced':'AREA[HasResults]true AND AREA[DesignAllocation]RANDOMIZED','countTotal':'true','pageSize':40,'fields':'NCTId,BriefTitle,LeadSponsorClass,EnrollmentInfo,OutcomeMeasuresModule'}

def fetch(path):
    params=PARAMS.copy()
    rows={}
    while True:
        r=requests.get(URL,params=params,timeout=40)
        if not r.ok:
            raise ValueError((r.status_code,r.text[:200]))
        data=r.json()
        if not rows:
            total=data['totalCount']
        for row in data['studies']:
            key=row['protocolSection']['identificationModule']['nctId']
            if key in rows:
                raise ValueError(key)
            rows[key]=row
        if 'nextPageToken' not in data:
            break
        params['pageToken']=data['nextPageToken']
        time.sleep(.6)
    if len(rows)!=total:
        raise ValueError('incomplete frame')
    raw=json.dumps(rows,sort_keys=True,separators=(',',':')).encode()
    with path.open('xb') as f:
        f.write(raw)
    print(len(rows),len(raw),hashlib.sha256(raw).hexdigest())

if __name__=='__main__':
    fetch(Path(sys.argv[1]))
