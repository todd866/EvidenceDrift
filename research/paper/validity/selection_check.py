"""Independently derive cells and weighted contrasts with SQLite. No case-level output."""
from pathlib import Path
import json,sqlite3
db=sqlite3.connect(':memory:')
db.execute('create table trial(id text primary key, industry int, posted int, yr, phase, size, timing, model, mask)')
for f in Path('frame1').glob('*.json'):
    for x in json.loads(f.read_bytes())['studies']:
        p=x['protocolSection']
        d=p['designModule']
        i=d['designInfo']
        if i.get('primaryPurpose')!='TREATMENT':continue
        s=p['statusModule']
        dt=s['startDateStruct']['date']
        sub=s['studyFirstSubmitDate']
        timing='same' if dt==sub else 'overlap' if sub.startswith(dt) or dt.startswith(sub) else 'early' if sub<dt else 'late'
        e=d.get('enrollmentInfo',{})
        n=e.get('count',0) if e.get('type')=='ACTUAL' else 0
        size=next(j for j,xmax in enumerate([0,49,99,249,499,float('inf')]) if n<=xmax)
        db.execute('insert into trial values (?,?,?,?,?,?,?,?,?)',(
            p['identificationModule']['nctId'],p['sponsorCollaboratorsModule']['leadSponsor']['class']=='INDUSTRY',
            x['hasResults'],s['primaryCompletionDateStruct']['date'][:4],str(d.get('phases',[])),
            size,timing,i.get('interventionModel'),i.get('maskingInfo',{}).get('masking')))
assert db.execute('select count(*),sum(industry),sum(posted),sum(industry*posted) from trial').fetchone()==(29005,7851,7834,3987)
print('minimum cells n industry posted industry_posted I_std rest_std gap_pp gap_I_mix gap_rest_mix')
for minimum in [1,5]:
    row=db.execute("""
    with cells as (select count(*) n,sum(industry) a, sum(posted) y,sum(posted*industry) z
      from trial group by yr,phase,size,timing,model,mask having a>=? and n-a>=?),
    rates as (select *,1.0*z/a u,1.0*(y-z)/(n-a) v from cells)
    select count(*),sum(n),sum(a),sum(y),sum(z),sum(n*u)/sum(n),sum(n*v)/sum(n),
           sum(n*(u-v))/sum(n),sum(a*(u-v))/sum(a),sum((n-a)*(u-v))/sum(n-a) from rates
    """,(minimum,minimum)).fetchone()
    print(minimum,*row[:5],*[round(x*100,3) for x in row[5:]])
    expected=next(l.split() for l in Path('composition.txt').read_text().splitlines() if l.startswith(f'nonindustry 6 {minimum} '))
    assert list(map(int,expected[3:6]))==[row[0],row[2],row[1]-row[2]]
    assert list(map(float,expected[-3:]))==[round(x*100,3) for x in row[5:8]]
