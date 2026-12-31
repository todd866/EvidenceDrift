"""White Figures 3/4 and Smit Table 3. Conditional arithmetic, no preferred repair."""
from contextlib import redirect_stdout
from io import StringIO
from math import sqrt
with redirect_stdout(StringIO()):
    from peer_synthesis import recovery, empower, pool, g
    from smit import fit, ids

def summary(x):
    return tuple(round(y,4) for y in x)

for name, data, s, t in [('recovery',recovery,1.51,1.48),('empowerment',empower,.04,.04)]:
    a,u,n,b,v,m = data[2]
    assert n==m==50 and u==v==round(s*sqrt(n),2)
    print(name,'published SD',u,v,'arm conversions',round(s*sqrt(n),2),round(t*sqrt(m),2))
    for label,row in [('published',data[2]),('as SD',(a,s,n,b,t,m)),
                      ('as SE',(a,s*sqrt(n),n,b,t*sqrt(m),m)),('omit',None)]:
        x=data[:2]+([row] if row else [])+data[3:]
        ci,q,_=pool(x)
        print(label,'Salzer g',round(g(*row)[0],3) if row else None,'DL',summary(ci),'Q',round(q,2))
        assert (ci[1]>0)==(label in ['published','as SE'])
        if label=='published':
            estimates={i:g(*r) for i,r in enumerate(x,1)}
            for method in ("DL","REML"):
                hk=fit(list(estimates),method=method,override=estimates,critical={3:4.302653,4:3.182446}[len(x)])
                print(method,'HK',summary(hk[:3]))
                assert hk[1]<0<hk[2]
for omit in [False,True]:
    keys=[i for i in ids('F') if not omit or i!=59]
    ci=fit(keys)[:3]
    print('Smit',len(keys),summary(ci))
    assert tuple(round(y,2) for y in ci)==((.06,-.01,.13) if omit else (.08,-.02,.18))
