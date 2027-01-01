"""Known genealogy controls for the v1.1 cobraa-path functions."""
from pathlib import Path
import sys
import numpy as np
from cobraafit import source
import utils as u
import BaumWelch_path as bp
from transition_matrix_path import Transition_Matrix_path


def rates(root):
    with source(root,'cmain') as pdf:
        lines = [v for v in pdf[4].get_drawings() if v['rect'].x0>287 and len(v['items'])>=61]
        colors = {v['fill'] for v in pdf[5].get_drawings() if v['type']=='fs' and .8<v['rect'].width<1}
    selected = [v for v in lines if v['color'] in colors]
    if len(selected)!=7:
        raise ValueError('curves')
    size = []
    for x in [350]+[376.87+i*6.258 for i in range(30)]:
        ys = [p.y for v in selected for _,p,q in v['items'] if p.y==q.y and p.x<x<q.x]
        if len(ys)<6:
            raise ValueError('missing steps')
        size.append(round((201.895-np.median(ys))*10/17.268,1))
    return 16/np.array(size+[size[-1]])


def setup(A,rho=.05):
    tm = Transition_Matrix_path(32,.075,50)
    Q = tm.write_tm(A,np.full(32,16/39.2),13,21,.21,rho,write_flat_Q=True)
    pi = bp.get_stationary_distribution_theory(Q).real.copy()
    E = u.write_emission_path_probs(len(Q),32,100,.0008,15,tm.T,13,21)
    w = np.r_[np.ones(13),np.tile([1.,0.],8),np.tile([1.,0.,.5],11)]
    if Q.min()<0 or pi.min()<0 or not np.allclose(Q.sum(axis=1),1) or not np.allclose(pi@Q,pi):
        raise ValueError('invalid transition')
    return Q,pi,E,w


def decode(sequence,params):
    Q,pi,E,w = params
    r = np.zeros(len(sequence),dtype=np.int64)
    if sequence.min()<0 or sequence.max()>=E.shape[1]:
        raise ValueError('emission index')
    f,s = u.forward_matmul_scaled_path_fcn(sequence,len(pi),pi,E,Q[None],100,.0008,None,None,None,r)
    b = u.backward_matmul_scaled_path_fcn(sequence,len(pi),Q[None],100,.0008,None,E,s,None,None,r)
    p = (f*b)[:,::10]
    return (w@p)/p.sum(axis=0)


def scores(counts,params):
    return np.concatenate([decode(v.ravel(),params).reshape(-1,10).mean(axis=1)
                           for v in np.array_split(counts,16)])


def fixed(cv,n=4096):
    rng = np.random.default_rng(591)
    sigma = np.sqrt(np.log1p(cv**2))
    multiplier = rng.lognormal(-sigma**2/2,sigma,(n,1))
    a,b = rng.poisson(.05*multiplier,size=(2,n,100))
    d = a.sum(axis=1)+rng.poisson(9*multiplier[:,0])
    independent = rng.poisson(14*multiplier[:,0])
    return a+b,d,independent


def summarize(label,data,params):
    counts,same,fresh = data
    x = scores(counts,params)
    low,high = x<.6,x>=.9
    print(label,len(x),sum(low),sum(high),end=' ')
    for y in (x,same,fresh):
        print(f'{y[low].mean():.3f}/{y[high].mean():.3f}',end=' ')
    ids = np.repeat(np.arange(16),len(x)//16)
    def gap(z,keep):
        return z[low&keep].mean()-z[high&keep].mean()
    changes = [gap(same,ids!=i) for i in range(16)]
    print(f'{gap(same,x>=0):.3f} {gap(fresh,x>=0):.3f} {min(changes):.2f}..{max(changes):.2f}',flush=True)


def trees(structure):
    """Single modern population or two modern stems. One archaic sampled earlier."""
    import msprime as ms
    demo = ms.Demography()
    for name,n in [('modern',16000),('archaic',4000),('A',16000),('B',39200),('root',19000)]:
        demo.add_population(name=name,initial_size=n)
    if structure=='single':
        demo.add_population_split(time=20000,derived=['modern','archaic'],ancestral='root')
    else:
        demo.add_admixture(time=10119,derived='modern',ancestral=['A','B'],proportions=[.79,.21])
        demo.add_mass_migration(time=20000,source='archaic',dest=structure,proportion=1)
        demo.add_population_parameters_change(time=41000,initial_size=2000,population='A')
        demo.add_population_split(time=51436,derived=['A','B'],ancestral='root')
    samples = [ms.SampleSet(2,population='modern',ploidy=1),
               ms.SampleSet(1,population='archaic',time=2500,ploidy=1)]
    reps = ms.sim_ancestry(samples=samples,demography=demo,sequence_length=2560000,
                           recombination_rate=1e-8,num_replicates=16,random_seed=5971)
    times = np.full((16,25600,3),np.nan)
    for j,ts in enumerate(reps):
        for tree in ts.trees():
            i,k = (int((p+49)//100) for p in tree.interval)
            if k>i:
                times[j,i:k] = (tree.tmrca(0,1),tree.tmrca(0,2),tree.tmrca(1,2))
    if not np.isfinite(times).all():
        raise ValueError("unfilled interval")
    return times.reshape(-1,100,3)


def mutations(times,cv):
    rng = np.random.default_rng(591)
    sigma = np.sqrt(np.log1p(cv**2))
    rate = 100*1.25e-8*rng.lognormal(-sigma**2/2,sigma,(len(times),1))
    hh,ha,hb = np.moveaxis(times,-1,0)
    shared = hh+ha-hb
    separate = 2*ha-2500-shared
    common = rng.poisson(shared*rate)
    counts = common+rng.poisson((2*hh-shared)*rate)
    same = common.sum(axis=1)+rng.poisson((separate*rate).sum(axis=1))
    fresh = rng.poisson(((2*ha-2500)*rate).sum(axis=1))
    return counts,same,fresh


def main(root):
    A = rates(root)
    print('size in thousands',*np.round(16/A,1))
    params = setup(A)
    from test_pathcontrol import validate
    validate(params,decode)
    print('case n low high scores same fresh same-gap fresh-gap leave-one-block gap')
    for name in ('single','A','B'):
        times = trees(name)
        for cv in ((0,.2,.3) if name=='single' else (0,)):
            summarize(f'{name}-{cv}',mutations(times,cv),params)
    for rho in (.025,.075):
        pars = setup(A,rho)
        for name in ('single','A','B'):
            summarize(f'{name}-rho{rho}',mutations(trees(name),0),pars)
    for cv in (0,.2,.3):
        summarize(f'fixed-{cv}',fixed(cv),params)


if __name__=='__main__':
    main(Path(sys.argv[1]))
