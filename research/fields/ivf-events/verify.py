"""Independent SQLite JSON traversal. Compare the full paired rows before signs."""
import csv,json,sqlite3,sys
from pathlib import Path
db=sqlite3.connect(':memory:')
db.execute('create table trials(raw text)')
db.execute("insert into trials select value from json_each(?, '$.studies')",(Path(sys.argv[1]).read_text(),))
sql="""
with modules as (
 select raw->>'$.protocolSection.identificationModule.nctId' as id,
 raw->'$.resultsSection.adverseEventsModule' as m from trials
), terms as (
 select modules.id, substr(k.key,1,1) as kind,t.key+1 as num,t.value as e
 from modules,json_each(m) k,json_each(k.value) t
 where json_array_length(m,'$.eventGroups')=2 and k.key in ('seriousEvents','otherEvents')
), pairs as (
 select 'n'||substr(terms.id,4)||kind||num as code,e->>'$.term' as term,
 x.value->>'$.numAffected' as a,x.value->>'$.numAtRisk' as n,
 y.value->>'$.numAffected' as c,y.value->>'$.numAtRisk' as m,
 x.value->>'$.numEvents' as u,y.value->>'$.numEvents' as v
 from terms,json_each(e,'$.stats') x,json_each(e,'$.stats') y
 where x.value->>'$.groupId'='EG000' and y.value->>'$.groupId'='EG001'
)
select *, (a*1.0/n-c*1.0/m)*(u*1.0/n-v*1.0/m)<0 from pairs
where u is not null and v is not null
"""
data=list(db.execute(sql))
with Path(__file__).with_name('results.tsv').open() as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
expected=[(r['id'],r['counted'],*(int(r[k]) for k in 'a n c m events_a events_c'.split())) for r in rows]
if sorted(t[:-1] for t in data)!=sorted(expected):
    raise ValueError('SQL disagrees with registry ledger')
print(len(rows),len(set(r['source'] for r in rows)),sorted(r[0] for r in data if r[-1]))
from collections import Counter
def sign(x):
    return (x>0)-(x<0)
orders=Counter()
recur=[]
for code,term,a,n,c,m,u,v,rev in data:
    orders[sign(a*m-c*n)*sign(u*m-v*n)]+=1
    if u>a or v>c:
        recur.append(code[:9])
    if rev and (a==c or u==v):
        print('one raw tie',code)
if orders!={1:270,0:6,-1:6} or (len(recur),len(set(recur)))!=(56,12):
    raise ValueError('check descriptive counts')
