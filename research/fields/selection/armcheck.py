"""Exact rounding intervals for single-time multi-arm LS means and contrasts."""
from depression_outcomes import out,hashlib,json,collections
from fractions import Fraction as F
from itertools import combinations
import re,sys
assert hashlib.sha256(json.dumps(out,sort_keys=True).encode()).hexdigest()=='a1234a016830a8a0aedda58bca23d659513bccdb77455b79a8816772df8b306d'
def read(s):
    if not re.fullmatch(r'[+-]?\d+(?:\.\d+)?',s):return None
    return F(s), F(1,2*10**len(s.partition('.')[2]))
def fits(a,b,d):
    return abs(abs(a[0]-b[0])-abs(d[0]))<=a[1]+b[1]+d[1]
assert fits(read('-6.04'),read('-4.57'),read('-1.48'))
assert not fits(read('-6.04'),read('-4.86'),read('-1.48'))
assert fits(read('0.0'),read('1.0'),read('1.15'))==False
assert fits(read('1.00'),read('0.00'),read('-1.01'))
rows=[]
for i,ms in out.items():
    for j,m in enumerate(ms):
        if m.get('paramType')!='LEAST_SQUARES_MEAN' or len(m.get('groups',[]))<3:continue
        cats=[c for cl in m.get('classes',[]) for c in cl.get('categories',[])]
        if len(cats)!=1:continue
        vals=cats[0].get('measurements',[])
        v={r['groupId']:read(r.get('value','')) for r in vals}
        if len(v)!=len(vals) or set(v)!={g['id'] for g in m['groups']} or not all(v.values()):continue
        for k,t in enumerate(m.get('analyses',[])):
            kind=t.get('paramType','').lower()
            if kind not in {'ls mean difference','least squares mean difference','mean difference (final values)','mean difference (net)'}:continue
            tag=frozenset(t.get('groupIds',[]))
            d=read(t.get('paramValue',''))
            if not d or len(tag)!=2 or not tag<=v.keys():continue
            pairs=[frozenset((a,b)) for a,b in combinations(v,2) if fits(v[a],v[b],d)]
            state=('tag only' if len(pairs)==1 else 'ambiguous') if tag in pairs else ('none' if not pairs else 'other' if len(pairs)==1 else 'others')
            rows.append((i,j,k,m['type'],kind.startswith(('ls ','least ')),state))
            if state=='other' and ('--all' in sys.argv or m['type']=='PRIMARY'):
                print(i,j,k,m['title'][:35],list(sorted(tag)),t['paramValue'],list(sorted(pairs[0])))
for title,subset in [('all',rows),('explicit LS',[r for r in rows if r[4]]),('primary',[r for r in rows if r[3]=='PRIMARY'])]:
    print(title,len({r[0] for r in subset}),len(subset),collections.Counter(r[-1] for r in subset))
    print('unique alternate by trial',collections.Counter(r[0] for r in subset if r[-1]=='other'))
# Confirm with independent single-record API requests.
from depression_outcomes import root
for i in ['NCT01360632','NCT01727726']:
    fresh=json.loads((root/(i+'-check.json')).read_text())
    assert fresh['resultsSection']['outcomeMeasuresModule']['outcomeMeasures']==out[i]
    print(i,fresh['protocolSection']['identificationModule']['orgStudyIdInfo'])
for m in out['NCT01360632'][:2]:
    p=sorted(F(t['pValue']) for t in m['analyses'])
    print('N',sum(int(x['value']) for x in m['denoms'][0]['counts']),
          'p',list(map(float,p)),'reject any',p[1]<=F(1,20) or p[0]<=F(1,40))
m=out['NCT01360632'][1]
v=[read(r['value']) for r in m['classes'][0]['categories'][0]['measurements']]
assert v[2]==read('6.33')
for idx,t in enumerate(m['analyses']):
    assert fits(v[idx],read('-6.33'),read(t['paramValue']))
