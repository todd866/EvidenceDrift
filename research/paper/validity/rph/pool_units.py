"""Crosswalk between reported endpoints and denominators, control first."""
from pathlib import Path
import hashlib, re, sys, math
import xml.etree.ElementTree as ET
from scipy.stats import t
from horizon_pool import sources, pool

HASHES = {'5330984':'1bc82829d0a8fffe55646677a5a85adbf5ae57f7cf207d58ba6a036ceca324a1',
          '9470687':'a566bc10dcee347af73cce641e0c6139d3f59ecabf771b38612dc105321f35e1',
          '10840415':'90a9ea78ced858f0f29606ca5b4b157b4c7f5c4b04424e67d160e05db729ba76'}


def text(e):
    return ' '.join(' '.join(e.itertext()).split())


def totals(row):
    if len(row)!=8:
        raise ValueError(row)
    return sum(row[1::2]),sum(row[::2])


def audit(root):
    a,b=sources(root)
    def read(key):
        data=(root/f'PMC{key}.xml').read_bytes()
        if hashlib.sha256(data).hexdigest()!=HASHES[key]:
            raise ValueError(key)
        return ET.fromstring(data)
    table=list(read('5330984').iter('table-wrap'))[1]
    rows=[[text(c) for c in r] for r in table.iter('tr')]
    if rows[2]!=['PGS (test)','No PGS (control)']*4:
        raise ValueError('arm order')
    def counts(label):
        [r]=[r for r in rows if r[0].startswith(label)]
        return totals([int(v.split()[0]) for v in r[1:]])
    def combine(outcome,unit):
        x,y=counts(outcome)
        n,m=counts(unit)
        return x,n,y,m
    ongoing=combine('Number of ongoing','Number of FETs')
    delivery=combine('Number of live births','Number of FETs')
    thaw=combine('Number of live births','Number of thaw')
    embryo=text(read('9470687'))
    if not (b[0]==ongoing and b[0]!=delivery and b[5]==(53,101,49,70)
            and 'per euploid embryo was 70.0% (49/70)' in embryo
            and '52.5% (53/101) for untested embryos' in embryo
            and 'No PGT-A n = 68 PGT-A n = 61' in embryo):
        raise ValueError('transfer rows')
    [r]=[text(r) for r in read('10840415').iter('tr') if text(r).startswith('Cumulative live-birth rate')]
    rates=[(int(x),int(y)) for x,y in re.findall(r'(\d+)/(\d+)',r)]
    if len(rates)!=4 or tuple(x+y for x,y in zip(rates[0]+rates[1],rates[2]+rates[3]))!=a[3]:
        raise ValueError('cumulative row')
    return b,delivery,thaw


def estimates(rows):
    mu,var,q=pool(rows)
    def ci(z):
        return tuple(round(math.exp(mu+k*math.sqrt(var)),4) for k in (0,-z,z))
    return ci(1.96),ci(t.ppf(.975,len(rows)-1))


def variants(b,delivery,thaw):
    yield 'printed',b
    yield 'delivery', [delivery]+b[1:]
    yield 'thaw', [thaw]+b[1:]
    yield 'omit embryo', b[:5]+b[6:]
    yield 'delivery and omit embryo', [delivery]+b[1:5]+b[6:]
    yield 'omit both', b[1:5]+b[6:]


if __name__=='__main__':
    for name,rows in variants(*audit(Path(sys.argv[1]))):
        print(name,rows[0],estimates(rows))
        print('leave one out',sum(estimates(rows[:i]+rows[i+1:])[0][1]>1 for i in range(len(rows))),len(rows))


def successes(transfers,embryos,events):
    """Conditional on single/double transfers and binary outcomes per embryo."""
    if not (0<transfers<=embryos<=2*transfers and 0<=events<=embryos):
        raise ValueError('incompatible counts')
    return range(max((events+1)//2, events-(embryos-transfers)),min(events,transfers)+1)


def grid(b,delivery):
    for c in successes(68,101,53):
        for p in successes(61,70,49):
            rows=[delivery]+b[1:5]+[(c,68,p,61)]+b[6:]
            m,v,_=pool(rows)
            yield c,p,math.exp(m),math.exp(m-1.96*math.sqrt(v))


if __name__=='__main__':
    rows=list(grid(*audit(Path(sys.argv[1]))[:2]))
    print('combinations',len(rows),'positive lower bound above one',sum(r[3]>1 for r in rows))
    for i in (2,3):
        print(min(rows,key=lambda r:r[i]),max(rows,key=lambda r:r[i]))
