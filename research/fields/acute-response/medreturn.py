"""Week-six outcome bounds, aggregate outputs only. Python, pandas, pyreadr."""
import csv
from collections import defaultdict
from hashlib import sha256
from statistics import median
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

import pyreadr


def fetch(url, digest):
    b = urlopen(url, timeout=45).read()
    if sha256(b).hexdigest() != digest:
        raise ValueError('source version changed')
    return b


def datasets():
    root = 'https://vincentarelbundock.github.io/Rdatasets/csv/'
    b = fetch(root+'lme4/schizophrenia.csv',
              'fdb213f152e4a43c60cc877687bde02155a23fcbdca239963cf4c2136908e7f2')
    vis, arm = defaultdict(dict), {}
    for r in csv.DictReader(b.decode().splitlines()):
        k,w = r['id'], int(r['Week'])
        assert arm.setdefault(k,r['TxDrug']) == r['TxDrug'] and w not in vis[k]
        vis[k][w] = float(r['imps79'])
    assert len(vis)==437
    for n in [2,1]:
        def response(v,w):
            return round(10*v[0])-round(10*v[w]) >= 10*n if w in v else None
        rows = [(arm[k]=='1',v[0],response(v,3),response(v,6))
                for k,v in vis.items() if 0 in v]
        assert len(rows)==434
        yield 'IMPS'+str(n),rows
    b = fetch('https://raw.githubusercontent.com/cran/rbmi/master/data/antidepressant_data.rda',
              'bdad3cc1f86798171d3f069b9ec21e73dff683656eb3dcfd96c16e6c5938c036')
    with NamedTemporaryFile(suffix='.rda') as tmp:
        tmp.write(b)
        tmp.flush()
        df = pyreadr.read_r(tmp.name)['antidepressant_data']
    print("median days",df.groupby("VISIT",observed=True).RELDAYS.median().to_dict())
    ratings = []
    rows = []
    for _,g in df.groupby('PATIENT'):
        assert g.BASVAL.nunique() == g.THERAPY.nunique() == 1 and g.VISIT.is_unique
        v = {int(i):float(y) for i,y in zip(g.VISIT,g.HAMDTL17) if y==y}
        p = {int(i):int(y) for i,y in zip(g.VISIT,g.PGIIMP) if y==y}
        assert all(1<=y<=7 for y in p.values())
        base = float(g.BASVAL.iloc[0])
        def flags(w):
            h = 2*v[w]<=base if w in v else None
            j = p[w]<=2 if w in p else None
            both = False if False in (h,j) else None if None in (h,j) else True
            return h,j,both
        ratings.append((g.THERAPY.iloc[0]=='DRUG',base,p))
        rows.append((g.THERAPY.iloc[0]=='DRUG',base,flags(6),flags(7)))
    assert len(rows)==172
    import numpy as np
    rng = np.random.default_rng(20270102)
    interaction = np.zeros(50000)
    for high in (False,True):
        for arm in (True,False):
            subset = [p for a,b,p in ratings if a==arm and (b>=18)==high]
            pairs = [(p[6]<=2,p[7]<=2) for p in subset if 6 in p and 7 in p]
            print('paired higher, active, both/lost/gained/neither',high,arm,
                  [pairs.count(k) for k in [(True,True),(True,False),(False,True),(False,False)]])
            final = [p[7]<=2 for p in subset if 7 in p]
            interaction += (1 if high==arm else -1)*rng.binomial(
                len(final),sum(final)/len(final),size=len(interaction))/len(final)
    print('interaction interval pp',np.round(100*np.quantile(interaction,[.025,.975]),2))
    for w in (4,5,6,7):
        for high in [False,True]:
            values = [[p[w] for a,b,p in ratings if (b>=18)==high and a==arm and w in p]
                      for arm in (True,False)]
            print('visit, higher, Ns, patient gaps at 1/2/3, mean rating gap',w,high,
                  list(map(len,values)),[round(100*sum(sign*sum(x<=cut for x in arm)/len(arm)
                  for sign,arm in zip([1,-1],values)),2) for cut in (1,2,3)],
                  round(sum(sign*sum(arm)/len(arm) for sign,arm in zip([1,-1],values)),3))
    for i,name in enumerate(['HAMD','PGI','both']):
        yield name,[(a,b,c[i],d[i]) for a,b,c,d in rows]


def summarize(rows):
    out = []
    for arm in [True,False]:
        flags = [y for a,b,e,y in rows if a==arm]
        out.append((flags.count(True),len(flags)-flags.count(None),len(flags)))
    return out


def report(label, rows):
    (x,n,N),(y,m,M) = summarize(rows)
    # x,y observed responders. A,B unresolved scores.
    A,B = N-n,M-m
    gaps = [((x+i)*M-(y+j)*N,i,j) for i in range(A+1) for j in range(B+1)]
    limited = [d for d,i,j in gaps if i*n<=x*A and j*m<=y*B]
    flip = min((j for d,i,j in gaps if d<=0 and i==0),default=None)
    print(label,(x,n,N),(y,m,M),'observed',round(100*(x/n-y/m),2),
          'bounds', [round(100*d/(N*M),2) for d in
                     [min(gaps)[0],max(gaps)[0],min(limited),max(limited)]],
          'flip',flip)
    assert min(gaps)[0] == x*M-(y+B)*N and max(gaps)[0] == (x+A)*M-y*N


for name,rows in datasets():
    mid = median(b for _,b,_,_ in rows)
    report(name,rows)
    for high in (False,True):
        report('higher' if high else 'lower',[r for r in rows if (r[1]>=mid)==high])
    for observed in [False,True]:
        print('prior response, final known?',observed,
              summarize([(a,b,None,e) for a,b,e,y in rows if (y is not None)==observed]))

    if name=='PGI':
        for cut in range(14,24):
            print('cut',cut)
            for high in (False,True):
                subset=[r for r in rows if (r[1]>=cut)==high]
                counts=summarize(subset)
                if min(n for x,n,N in counts)>=10:
                    report('higher' if high else 'lower',subset)
                else:
                    print('sparse')
