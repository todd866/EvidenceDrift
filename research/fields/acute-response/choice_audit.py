"""Within-trial contrasts and a Metapsy depression-psyctr 24.0.2 screen (ODC-By)."""
import csv, io, hashlib, subprocess
from collections import defaultdict,Counter
from fractions import Fraction as F
import pymupdf

def fetch(url,pin):
    data=subprocess.check_output(['curl','-fsSL','--max-time','60',url])
    assert hashlib.sha256(data).hexdigest()==pin
    return data

def manuscript(url,pin):
    with pymupdf.open(stream=fetch(url,pin),filetype='pdf') as doc:
        return ' '.join(' '.join(p.get_text() for p in doc).split())

k=manuscript('https://www.actonsocialanxiety.ca/pdf/Kocovski_Fleming_Hawley_Huta_Antony2013BRAT-1.pdf',
 '1e03c239bae9740ca4eed549bd25ea57fe64445595aa10ace736cef47c5af76e')
m=manuscript('https://www.vt-mander.de/papers/Mander_et_al-2019-Journal_of_Clinical_Psychology.pdf',
 '98b61ceb22c27a8f4bb77ef1a850a83abeb9099645a75a112099f467881a4bec')
assert '15.85 9.28 17.04 10.27 16.15 10.50' in k and '12.45a 9.64 12.41a 8.74 16.32b 9.89' in k
assert '28.91 (9.49) 24.17 (12.27) 24.96 (11.40)' in m and '18.90 (12.42) 14.50 (11.82) 15.01 (12.67)' in m
for x,y,controls in [(1704,1241,[(1585,1245),(1615,1632)]),(2891,1890,[(2417,1450),(2496,1501)])]:
    for a,b in controls:
        print('baseline, endpoint, change contrasts',(a-x)/100,(b-y)/100,(b-y-a+x)/100)

raw=fetch('https://raw.githubusercontent.com/metapsy-project/data-depression-psyctr/24.0.2/data.csv',
 '4695dcf3fb9e8852411ac53aedf592d697743b9bc081569abbe59eefd587d98d')
rows=list(csv.DictReader(io.StringIO(raw.decode()),delimiter=';'))
def pair(r,k):return tuple(r[k+'_arm'+j] for j in '12')
def parse(s):
    return F(s.replace(',','.')),F(1,2*10**len(s.partition(',')[2]))
flags=[]
groups=defaultdict(list)
for r in rows:
    if r['outcome_type']!='msd':continue
    key=tuple(r[x] for x in ['study','instrument','condition_arm1','multi_arm1','time_weeks','n_arm1','mean_arm1','sd_arm1'])
    groups[key].append((r['condition_arm2'],parse(r['.g'])[0]))
    if 'NA' in pair(r,'mean')+pair(r,'baseline_m'):continue
    def gap(k):
        (a,s),(b,t)=map(parse,pair(r,k))
        return b-a,s+t
    e,u=gap('mean')
    b,v=gap('baseline_m')
    stable_n=pair(r,'n')==pair(r,'baseline_n') and all(x.isdigit() for x in pair(r,'n'))
    flips=e*(e-b)<0
    robust=flips and abs(e)>u and abs(e-b)>u+v
    flags.append((r['study'],stable_n,flips,robust,e*(e-b/2)<0,e>0))
for subset in [flags,[r for r in flags if r[1]]]:
    print('rows, labels',len(subset),len({r[0] for r in subset}))
    for idx in [2,3,4]:
        hit=[r for r in subset if r[idx]]
        print('flag',idx,len(hit),len({r[0] for r in hit}),'positive endpoint',sum(r[-1] for r in hit))
same={k:v for k,v in groups.items() if len(set(c for c,g in v))>1}
wl={k:v for k,v in same.items() if any(c=='wl' for c,g in v)}
for block in [same,wl]:
    flip=[k for k,v in block.items() if min(g for c,g in v)<0<max(g for c,g in v)]
    print('control matches, labels, straddle zero, affected labels',len(block),len({k[0] for k in block}),len(flip),len({k[0] for k in flip}))
print('waitlist largest',sum(min(g for c,g in v if c=='wl')>max(g for c,g in v if c!='wl') for v in wl.values()))
print('waitlist groups per study',Counter(k[0] for k in wl))
from statistics import mean,median
diffs=defaultdict(list)
for k,v in wl.items():
    diffs[k[0]].append(min(g for c,g in v if c=='wl')-max(g for c,g in v if c!='wl'))
effects=[mean(v) for v in diffs.values()]
for name,v in diffs.items():print(name,len(v),round(float(mean(v)),4))
print('mean, median, range of one-label omissions',float(mean(effects)),float(median(effects)),
      sorted(float(mean(effects[:i]+effects[i+1:])) for i in range(len(effects))))
# The common focal arm cancels from raw contrasts. Count each distinct
# pair of control summaries once per study and instrument.
raw_controls=defaultdict(set)
for r in rows:
    key=tuple(r[x] for x in ['study','instrument','condition_arm1','multi_arm1','time_weeks','n_arm1','mean_arm1','sd_arm1'])
    if key in wl:
        raw_controls[key[:2]].add((r['condition_arm2'],parse(r['baseline_m_arm2'])[0],parse(r['mean_arm2'])[0]))
for k,values in sorted(raw_controls.items()):
    (b,e),=[(b,e) for c,b,e in values if c=='wl']
    for c,x,y in sorted(values):
        if c!='wl':print(k,c,'endpoint, changes',float(e-y),float((e-b)-(y-x)))
