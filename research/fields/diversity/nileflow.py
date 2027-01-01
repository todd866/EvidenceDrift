"""Simulate short haplotype panels with a ghost return source and two exits."""
from pathlib import Path
import sys
import msprime as ms
import numpy as np


def model(gap=500,pulse=None):
    d=ms.Demography()
    for name in ['source','other','west','left','right','extra','hub','ne','root']:
        d.add_population(name=name,initial_size=15000)
    d.add_population_split(time=1400,derived=['left','right','extra'],ancestral='hub')
    d.add_population_parameters_change(time=1400,initial_size=2000,population='hub')
    if pulse:
        d.add_mass_migration(time=1650,source=pulse,dest="hub",proportion=.2)
    d.add_mass_migration(time=2100,source='hub',dest='source',proportion=1)
    d.add_population_split(time=2100+gap,derived=['source','other'],ancestral='ne')
    d.add_population_split(time=3700,derived=['ne','west'],ancestral='root')
    return d


def draw(count,seed,gap=500,pulse=None):
    samples=[ms.SampleSet(50,population=p,ploidy=1,time=t) for p,t in
             [('source',0),('other',0),('west',0),('hub',1650),('left',0)]]
    samples+=[ms.SampleSet(n,population=p,ploidy=1,time=0)
              for n,p in [(100,'left'),(100,'right'),(200,'extra')]]
    for i,ts in enumerate(ms.sim_ancestry(samples=samples,demography=model(gap,pulse),
                            sequence_length=1500,recombination_rate=1e-8,
                            num_replicates=count,random_seed=seed)):
        mts=ms.sim_mutations(ts,rate=1.25e-8,model=ms.BinaryMutationModel(),random_seed=seed+1+i)
        if i==0:
            assert np.array_equal(ts.nodes_population[ts.samples()],
                                  np.repeat([0,1,2,6,3,3,4,5],[50]*5+[100,100,200]))
        yield mts.genotype_matrix().astype(np.int16)


def block(g,strict=False):
    # Discovery in three external samples. Greedy clique seeded at each site.
    v=g[:,250:]
    f=v.mean(axis=1)
    keep=np.flatnonzero((f>0)&(f<1))
    if len(keep)<3:
        return
    x=v[keep]
    a=f[keep,None]
    b=a.T
    D=x@x.T/v.shape[1]-a*b
    r2=D**2/(a*b*(1-a)*(1-b))
    dp=abs(D)/np.where(D>=0,np.minimum(a*(1-b),b*(1-a)),np.minimum(a*b,(1-a)*(1-b)))
    ok=(r2>=.8-1e-10) if strict else (dp>=.8-1e-10)
    for start in range(len(x)-2):
        group=[start]
        for j in range(start+1,len(x)):
            if ok[j,group].all():
                group.append(j)
                if len(group)==6:
                    break
        if len(group)>=3:
            return (1<<np.arange(len(group)))@g[keep[group]]


def generate(root,pulse=None):
    for seed in [213712,832416]:
        result=[[],[]]
        for g in draw(20000,seed,pulse=pulse):
            for j in range(2):
                code=block(g,j)
                if code is not None:
                    result[j].append(code.astype('u1'))
        for j in range(2):
            np.save(root/f'flow{pulse}{seed}_{j}.npy',np.stack(result[j]))


def freq(code):
    rows=np.arange(len(code))[:,None]*64
    return np.bincount((rows+code).ravel(),minlength=len(code)*64).reshape(-1,64).astype('i2')


def metrics(african,external):
    a,b,w=african
    only=[a&~b&~w,b&~a&~w,w&~a&~b]
    shared=a&b&w
    alltypes=a|b|w
    return np.array([alltypes.sum()/len(a),100*shared.sum()/alltypes.sum(),
                     *[m.sum()/len(a) for m in only],
                     *[100*(m&(external>cut)).sum()/m.sum() for cut in [0,20] for m in only[:2]]])


def setup(code):
    ext=freq(code[:,250:450])
    west=freq(code[:,100:140])>0
    return code,ext,west


def sample(data,north,r=0,donor=3,n=40,s=40,other=0):
    # r of n retained Egypt chromosomes are drawn from the return source.
    assert 0<=r<=20 and 0<=other<=20 and r<=n<=50 and other<=s<=50
    code,ext,w=data
    i,j=(0,50) if north else (50,0)
    a=np.concatenate([code[:,i:i+n-r],code[:,50*donor:50*donor+r]],axis=1)
    b=np.concatenate([code[:,j:j+s-other],code[:,200+40-other:240]],axis=1)
    return metrics([freq(a)>0,freq(b)>0,w],ext)


def data(root,pulse,j,seed=None):
    arrays=[np.load(root/f'flow{pulse}{s}_{j}.npy') for s in
            ([213712,832416] if seed is None else [seed])]
    return setup(np.vstack(arrays))


def show(label,v):
    print(label,' '.join(f'{x:.3f}' for x in v))


def report(root,chart):
    import matplotlib.pyplot as plt
    # Public Figure 2A counts and S6A bars from the companion reconstruction.
    obs=np.array([41141/18114,100*29933/41141,1776/18114,2156/18114,2590/18114,
                  36.39,22.76,2.60,4.54])
    print('types/block, shared %, Egypt/Ethiopia/west only per block, Egypt/Ethiopia % seen, % above 10')
    show('published',obs)
    fig,axes=plt.subplots(1,2,figsize=(10,4.3),layout='constrained')
    for j in [0,1]:
        base=data(root,None,j)
        print('marker rule',["D prime","r squared"][j])
        records=[]
        for north in [False,True]:
            for pulse in [None,'source' if north else 'other']:
                current=base if not pulse else data(root,pulse,j)
                label=('N' if north else 'S')+(' return' if pulse else ' only')
                v=sample(current,north)
                records.append(v)
                if pulse:
                    show(('S' if north else 'N')+' return into Ethiopia',sample(current,not north))
                show(label+' '+str(len(current[0])),v)
                for seed in [213712,832416]:
                    show(str(seed),sample(data(root,pulse,j,seed),north)[5:])
                for n,s in [(30,50),(50,30)]:
                    show(f'{n}/{s}',sample(current,north,n=n,s=s)[5:])
        for north in [False,True]:
            for r in [0,2,4,8,12]:
                for other in [0,4]:
                    show(f'late residual {"N" if north else "S"} {r}/40 {other}/40',
                         sample(base,north,r,4,other=other)[5:])
        v=np.vstack([*records,obs])
        ax=axes[j]
        x=np.arange(len(v))
        ax.bar(x-.18,v[:,5]-v[:,6],width=.36,label='Seen at least once',color='#126866')
        ax.bar(x+.18,v[:,7]-v[:,8],width=.36,label='Above 10%',color='#b44f26')
        ax.axhline(0,color='k',lw=.8)
        ax.set(xticks=x,xticklabels=['South','South\n+ return','North','North\n+ return','Published'],
               ylabel='Egypt minus Ethiopia (percentage points)',title=['D′ filter','r² filter'][j])
        ax.legend(loc='upper left',fontsize=8)
        ax.set_ylim(-20,45)
    fig.savefig(chart,dpi=160)


if __name__=='__main__':
    root=Path(sys.argv[1])
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=3) as pool:
        list(pool.map(generate,[root]*3,[None,'other','source']))
    report(root,sys.argv[2])
