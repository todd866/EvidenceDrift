"""Exploratory paired endpoint audit. Indices refer to the frozen registry snapshot."""
from depression_outcomes import out,json,hashlib,collections
import re
assert hashlib.sha256(json.dumps(out,sort_keys=True).encode()).hexdigest()=='a1234a016830a8a0aedda58bca23d659513bccdb77455b79a8816772df8b306d'
selected={"00797966":11,"01052077":7,"01360632":18,"01153009":1,"01153347":1,"01157078":1,"01163266":1,"01179516":1,"01197508":1,"01256177":1,"01360645":18,"01421134":5,"01482221":3,"01727726":4,"02389816":1,"02989727":2}
frame={}
for i,ms in out.items():
    titles=[m['title'] for m in ms if re.search('MADRS|montgomery',m['title'],re.I)
            and any('pValue' in t for t in m.get('analyses',[]))]
    if any(re.search('response|respond|50%',t,re.I) for t in titles):
        frame[i]=titles
print('title hits',len(frame),'remaining',sorted(i for i in frame if i[3:] not in selected))
def verdict(t):
    q=t['pValue']
    assert re.fullmatch(r'<?\d*\.\d+',q)
    return float(q.lstrip('<'))<.05 or q=='<0.05'
pairs=[]
for k,j in selected.items():
    i='NCT'+k
    assert i in frame
    c,r=out[i][0],out[i][j]
    assert c['type']=='PRIMARY' and c['groups']==r['groups']
    assert '50' in r['title']+r.get('description','')
    if k=='02989727':
        assert len(c['analyses'][0]['groupIds'])==4
        continue
    if k=='01727726':
        print('conflict',[(g['id'],g['title']) for g in c['groups']],c['analyses'][0]['groupIds'])
        assert c['analyses'][0]['groupIds']==['OG000','OG001']
        v=[float(x['value']) for x in c['classes'][0]['categories'][0]['measurements']]
        assert v==[-6.04,-4.86,-4.57] and c['analyses'][0]['paramValue']=='-1.48'
        continue
    labels={g['id']:g['title'] for g in c['groups']}
    for t in c['analyses']:
        arms=set(t['groupIds'])
        assert len(arms)==2 and any('placebo' in labels[h].lower() for h in arms)
        match=[u for u in r['analyses'] if set(u['groupIds'])==arms and
               (k not in ('00797966','01052077','01360632') or 'Week 14' in u.get('groupDescription',''))]
        assert len(match)==1
        u=match[0]
        pairs.append((i,c['denoms']==r['denoms'],verdict(t),verdict(u)))
        if verdict(t)!=verdict(u):print(i,sorted(labels[h] for h in arms),t['pValue'],u['pValue'],u.get('paramValue'))
for rows in [pairs,[p for p in pairs if p[1]]]:
    print('trials, discordant trials, contrast counts',len({p[0] for p in rows}),
          len({p[0] for p in rows if p[2]!=p[3]}),collections.Counter(p[2:] for p in rows))
