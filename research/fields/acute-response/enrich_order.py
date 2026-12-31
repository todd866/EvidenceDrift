"""Synthetic witnesses, not estimates. V voluntary, I involuntary readmission."""
from statistics import quantiles
from hashlib import sha256
from urllib.request import urlopen
from xml.etree import ElementTree as ET

def body(i, digest):
    raw=urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{i}.1/PMC{i}.1.xml',timeout=30).read()
    assert sha256(raw).hexdigest()==digest
    return ' '.join(''.join(ET.fromstring(raw).find('body').itertext()).split())

plan=body(7478470,'4146d7139bd182126111a3be6af5b41480fa8b607f5d8c0318432fe90107b0d3')
assert 'Type of psychiatric admission (voluntary or compulsory, as recorded by site) for first readmission' in plan
paper=body(8776565,'e189ec36ffca0210afa10bc85f826ec3600a408adba2445dcf242cd4dac4ac2e')
for phrase in ['136 (47%) of 287','146 (50%) of 291','1 (0–1)‡1 (0–2)','57 (27–128)‡61 (26–99)','107 (46–180)‡104 (36–201)']:
    assert phrase in paper,phrase

def arm(peer, first_i):
    n,typed,k = (287,257,136) if peer else (291,253,146)
    mix='IV' if first_i else 'VI'
    paths=(['V']*22+['I']*50+[mix]*28+['VV']*36 if peer
           else ['V']*50+['I']*50+[mix]*46)
    assert len(paths)==k
    first=[36,104,201] if peer else [46,107,180]
    days=[26,61,99] if peer else [27,57,128]
    def block(t):
        m=2*k//5
        return [t[0]]*m+[t[1]]*(k-2*m)+[t[2]]*m
    times,stays=block(first),block(days)
    # Middle block must cover the median, outer blocks cover both quartiles.
    counts = [[len(x),x.count('V'),x.count('I')] for x in paths]
    targets=[[1,1,2],[0,1,2 if peer else 1],[0,1,1],first,days]
    for v,q in zip([*zip(*counts),times,stays],targets,strict=True):
        for method in ['inclusive','exclusive']:
            assert quantiles(v,method=method)==q
    assert all(t+s+len(x)-1<=365 for t,s,x in zip(times,stays,paths))
    # Put all type-missing records among those with no return, one possible allocation.
    assert k<=typed<=n
    summary=list(zip(counts,times,stays))+[([0,0,0],None,0)]*(typed-k)+[([0,None,None],None,0)]*(n-typed)
    return summary,sum(x[0]=='I' for x in paths),n

for peer in (False,True):
    assert arm(peer,True)[0]==arm(peer,False)[0]
for order in (False,True):
    _,p,np=arm(True,order)
    _,c,nc=arm(False,not order)
    print('peer,usual,percentage-point difference',p,np,c,nc,round(100*(p/np-c/nc),2))
    assert (p*nc>c*np)==order
