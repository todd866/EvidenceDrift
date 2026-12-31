"""Outcome title screen, then restricted two-group extractions in the frozen frame."""
from collections import Counter
from decimal import Decimal as D
import json,re,sys,hashlib
from pathlib import Path
from statistics import median
from scipy.stats import fisher_exact

HASH='8c2b700e238f4fa5e37db160c7dd47c4c9018e8df2e6f8f3109ab0db3c8e68c9'
EXCLUDE={'01103973':'cycle two publication','00951171':'biochemical','01202656':'sacs','01909570':'transfer',
         '02354963':'cycle','02802176':'embryos','03164551':'transfer',
         '01040351':'transfer','01225835':'per protocol','03088137':'per protocol',
         '01497197':'retrieval subset','01185782':'restricted analysis',
         '00335725':'treated subset','03809429':'evaluable subset'}


def tag(title):
    s=title.lower()
    if re.search('miscarriage|preterm delivery|pregnancy loss',s):
        return ''
    if re.search(r'\bclinical pregnan',s):
        return 'C'
    if re.search(r'\blive[ -]?(birth|born)',s):
        return 'L'
    return ''


def posted(o):
    return any(re.fullmatch(r'\d+(?:\.\d+)?',m.get('value',''))
               for c in o.get('classes',[]) for cat in c.get('categories',[])
               for m in cat.get('measurements',[]))


def integer(value,n,percent):
    v=D(value)
    if not percent:
        return int(v) if 0<=v<=n and v==int(v) else None
    tolerance=D(10)**v.as_tuple().exponent/2
    xs=[k for k in range(n+1) if abs(100*k-n*v)<=n*tolerance]
    return xs[0] if len(xs)==1 else None


def pair(o):
    gs=o.get('groups',[])
    if len(gs)!=2 or len(o.get('denoms',[]))!=1:
        return None
    denom=o['denoms'][0]
    if denom.get('units','').lower()!='participants':
        return None
    n={c['groupId']:int(c['value']) for c in denom['counts']}
    c=o['classes'][0]
    cat=c['categories'][0]
    if cat.get('title','').lower() not in ('','yes','positive'):
        return None
    ms={m['groupId']:m['value'] for m in cat['measurements']}
    arms=[]
    for g in gs:
        i=g['id']
        if i not in n or i not in ms or n[i]<=0:
            return None
        x=integer(ms[i],n[i],'percent' in o.get('unitOfMeasure','').lower())
        if x is None:
            return None
        arms.append((x,n[i]))
    return arms


def score(p):
    (a,n),(b,m)=p
    return (n+m,round(100*abs(a/n-b/m),4),float(fisher_exact([[a,n-a],[b,m-b]]).pvalue))


def screen(key,r):
    p=r['protocolSection']
    sponsor=p['sponsorCollaboratorsModule']['leadSponsor']['class']
    count=p['designModule']['enrollmentInfo']['count']
    os=r.get('resultsSection',{}).get('outcomeMeasuresModule',{}).get('outcomeMeasures',[])
    tags={t:[o for o in os if tag(o['title'])==t and posted(o)] for t in 'CL'}
    c,l=tags['C'],tags['L']
    flags=('C' if c else '-')+('L' if l else '-')
    primary=''.join(t for t in tags if any(o['type']=='PRIMARY' for o in tags[t]))
    item=[key,sponsor,flags,primary,count]
    if not c:
        return item+['no C',None,None]
    if len(c[0].get('groups',[]))!=2:
        return item+['group count',None,None]
    if key[3:] in EXCLUDE:
        return item+[EXCLUDE[key[3:]],None,None]
    cp=pair(c[0])
    if not cp:
        return item+['unresolved',None,None]
    lp=pair(l[0]) if l else None
    if lp and ([x[1] for x in lp]!=[x[1] for x in cp] or
               [g['title'] for g in l[0]['groups']]!=[g['title'] for g in c[0]['groups']]):
        lp=None
    return item+['equal' if score(cp)[0]==count else 'other',cp,lp]


def report(rows):
    print(Counter((r[2],r[3]) for r in rows))
    print(Counter((r[1]=='INDUSTRY',r[2]) for r in rows))
    print(Counter(r[5] for r in rows))
    for key,s,flags,pr,n,why,c,l in rows:
        if c:
            print(key,flags,why,c,l,score(c)[:2],round(score(c)[2],4),
                  score(l)[:2] if l else '-')
        elif why=='unresolved':
            print(key,why)
    for cond in (False,True):
        a=[[sum(r[2]==f and (r[1]=='INDUSTRY')==i and
                (not cond or 'C' in r[3]) for r in rows) for f in ('CL','C-')]
           for i in (True,False)]
        print('sponsor',cond,a,fisher_exact(a))
    print('paired',[(r[0],round(score(r[7])[2],5)) for r in rows if r[7]])
    for same in (False,True):
        for flag in ('C-','CL'):
            v=[score(c) for _,_,f,_,_,why,c,l in rows if f==flag and c and
               (not same or why=='equal')]
            if v:
                print(same,flag,len(v),median(x[0] for x in v),median(x[1] for x in v),
                      sum(x[2]<.05 for x in v))


if __name__=='__main__':
    raw=Path(sys.argv[1]).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=HASH:
        raise ValueError('frame changed, review mapping')
    rows=[screen(k,r) for k,r in json.loads(raw).items()]
    if len(sys.argv)>2:
        with Path(sys.argv[2]).open('w') as f:
            print('study,sponsor,labels,primary,enrolled,screen,cp1,n1,cp2,n2,lb1,lb2',file=f)
            for k,s,t,p,n,w,c,l in rows:
                print(k,s,t,p,n,w,*(sum((list(a) for a in c),[]) if c else ['']*4),
                      *([a for a,b in l] if l else ['']*2),sep=',',file=f)
    report(rows)
