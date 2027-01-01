"""Aggregate pairwise LD across Phase 3 panels. No genotype files."""
from pathlib import Path
from statistics import median
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json
import subprocess
import sys
from vaultjoin import extract,pins

panels=set('ACB ASW BEB CDX CEU CHB CHS CLM ESN FIN GBR GIH GWD IBS ITU JPT KHV LWK MSL MXL PEL PJL PUR STU TSI YRI'.split())

def parse(data,a,b):
    assert isinstance(data,list)
    out={}
    for row in data:
        assert {row['variation1'],row['variation2']}=={a,b}
        if not row['population_name'].startswith('1000GENOMES:phase_3:'):
            continue
        panel=row['population_name'].removeprefix('1000GENOMES:phase_3:')
        assert panel in panels and panel not in out
        value=float(row['r2'])
        assert 0<=value<=1
        out[panel]=value
    return out

def bounds(values,cut=.8):
    n=sum(v>=cut for v in values.values())
    return n,n+len(panels-values.keys())

def get(root,a,b):
    path=root/'ld'/f'{a}-{b}.json'
    if not path.exists():
        url=f'https://rest.ensembl.org/ld/human/pairwise/{a}/{b}?content-type=application/json'
        data=subprocess.check_output(['curl','-fsSL','--max-time','90','--retry','3',url])
        parse(json.loads(data),a,b)
        path.write_bytes(data)
    return parse(json.loads(path.read_bytes()),a,b)

def pairs(d,s):
    return [(a,b,abs(x-y)) for c,x,a,*_ in s for q,y,b in d
            if c==q and abs(x-y)<=500000]

def run(root):
    for name,pin in pins.items():
        assert sha256((root/name).read_bytes()).hexdigest()==pin
    d,s=extract(root)
    rows=sorted(pairs(d,s),key=lambda p:p[2])
    assert len(rows)==19 and len(set(a for a,b,n in rows))==10
    rows.extend((a,'rs3012465',None) for a in ('rs296418','rs11759873'))
    (root/'ld').mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        results=list(pool.map(lambda p:get(root,*p[:2]),rows))
    print('markers distance_or_extra returned min median max count_ge_0.8_lower upper count_ge_0.9_lower upper')
    for (a,b,n),values in zip(rows,results):
        v=list(values.values())
        summary=[f'{x:.6f}' for x in (min(v),median(v),max(v))] if v else ['NA']*3
        print(a,b,n or 'extra',len(v),*summary,*bounds(values),*bounds(values,.9))
    print('main comparisons, reported of possible',sum(len(v) for v in results[:19]),19*26)
    print('nearby pairs below 50kb panel with lowest and highest returned r2 (ties alphabetical)')
    for (a,b,n),v in zip(rows[:4],results[:4]):
        print(a,b,min(sorted(v),key=v.get),max(sorted(v),key=v.get))
    print('canonical LD digest',sha256(json.dumps(results,sort_keys=True).encode()).hexdigest())
if __name__=='__main__':
    run(Path(sys.argv[1]))
