"""Decode synthetic genealogies from independently fitted demographic histories."""
from pathlib import Path
import sys
import hashlib
import demes
import msprime as ms
import numpy as np
from pathcontrol import rates,setup,mutations,scores,decode
from test_pathcontrol import validate
from archaiclink import extract

DATES = (560000,700000,1000000)


def models(root):
    for line in Path(__file__).with_name('stem-inputs.tsv').read_text().splitlines()[:5]:
        path,digest = line.split()
        raw = (root/path).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=digest:
            raise ValueError(path)
        g = demes.loads(raw.decode())
        if g.generation_time!=29 or g.time_units!='years':
            raise ValueError('calendar')
        yield Path(path).stem,g


def simulate(g,branch='MSL',seed=9021,blocks=16):
    dem = ms.Demography.from_demes(g)
    exchange = any({m.source,m.dest}=={'stem1','stem2'} and m.rate>0 for m in g.migrations)
    if exchange:
        for t in DATES:
            dem.add_census(time=t/29)
        dem.sort_events()
    samples = [ms.SampleSet(2,population=branch,ploidy=1),
               ms.SampleSet(1,population='Vindija',time=2500,ploidy=1)]
    if exchange:
        # Keep the tree alive through all census dates, including after local coalescence.
        samples.append(ms.SampleSet(1,population='anc',time=2e6/29,ploidy=1))
    seqs = ms.sim_ancestry(samples=samples,demography=dem,sequence_length=1280000,
                           recombination_rate=1e-8,num_replicates=blocks,random_seed=seed)
    data = np.full((blocks,12800,3),np.nan)
    occupancy = np.full_like(data,np.nan)
    for j,ts in enumerate(seqs):
        pops,times = ts.nodes_population,ts.nodes_time
        for tree in ts.trees():
            i,k = (int((p+49)//100) for p in tree.interval)
            if k<=i:
                continue
            data[j,i:k] = (tree.tmrca(0,1),tree.tmrca(0,2),tree.tmrca(1,2))
            if exchange:
                nodes = [0,1]
                for h,t in enumerate(DATES):
                    for z in range(2):
                        while nodes[z]>=0 and times[nodes[z]]<t/29:
                            nodes[z] = tree.parent(nodes[z])
                        if nodes[z]<0 or times[nodes[z]]!=t/29 or dem[pops[nodes[z]]].name not in ('stem1','stem2'):
                            raise ValueError('census')
                    occupancy[j,i:k,h] = sum(dem[pops[u]].name=='stem1' for u in nodes)/2
    if not np.isfinite(data).all() or exchange and not np.isfinite(occupancy).all():
        raise ValueError('missing bins')
    return data.reshape(-1,100,3),occupancy.reshape(-1,100,3).mean(axis=1) if exchange else None


def summarize(name,x,y,fresh=None,occ=None):
    lo,hi = x<.6,x>=.9
    def gap(z,keep):
        return z[lo&keep].mean()-z[hi&keep].mean()
    print(name,len(x),sum(lo),sum(hi),*(f'{z:.3f}' for z in
          (x[lo].mean(),x[hi].mean(),y[lo].mean(),y[hi].mean(),gap(y,x>=0))),end='')
    if fresh is None:
        print()
        return
    ids = np.repeat(np.arange(16),len(x)//16)
    def span(z):
        a = [gap(z,ids!=i) for i in range(16)]
        return f'{min(a):.3f}..{max(a):.3f}'
    print(f' {gap(fresh,x>=0):.3f}',span(y),flush=True)
    if occ is not None:
        for t,z in zip(DATES,occ.T):
            print(t,*(f'{v:.4f}' for v in (z.mean(),z[lo].mean(),z[hi].mean(),gap(-z,x>=0))),span(-z))


def main(root):
    print('case n low high meanScoreLow meanScoreHigh divLow divHigh low-high fresh-gap leave-one-block gap')
    print('census rows: year mean low high high-low leave-one-block difference')
    x,y,c = next(extract(root))
    summarize('Fig5a',x,y)
    use = abs(c-.565)<.001
    summarize('Fig5a-MSL',x[use],y[use])
    params = setup(rates(root))
    validate(params,decode)
    from test_stemdecode import check
    for name,g in models(root):
        data,occ = simulate(g)
        h,d,f = mutations(data,0)
        summarize(name,scores(h,params),d,f,occ)
        if occ is not None:
            check(g,'MSL',data,occ)
            for cv in (.2,.3):
                h,d,f = mutations(data,cv)
                summarize(name+f'-cv{cv}',scores(h,params),d,f,occ)
            data,occ = simulate(g,'MSL',seed=9023)
            h,d,f = mutations(data,0)
            summarize(name+'-repeat',scores(h,params),d,f,occ)
            check(g,'MSL',data,occ)
            data,occ = simulate(g,'Gumuz',seed=9022)
            check(g,'Gumuz',data,occ)
            h,d,f = mutations(data,0)
            summarize(name+'-Gumuz',scores(h,params),d,f,occ)


if __name__=='__main__':
    main(Path(sys.argv[1]))
