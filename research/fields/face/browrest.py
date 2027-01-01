"""Ground springs at the cut edges of both isolated CT strips."""
from itertools import product
from multiprocessing import get_context
import os
import sys
import numpy as np
from browsecond import strip, reduce_scan, run, build, variants
from browpairs import data

CASES = [('free',0)] + list(product(('ends','rims','frame'),(8,80,800)))


def supports(nodes, layout, total):
    x,_,z = nodes.T
    ends = (x==0) | (x==x.max())
    rims = (z==0) | (z==z.max())
    edge = {'free':ends,'ends':ends,'rims':rims,'frame':ends|rims}[layout]
    return edge*(total/edge.sum())


def impact(job):
    amount,layout,total,h = job
    model = models[amount]
    springs = supports(model[0],layout,total)
    trace = np.empty((round(400/h)+1,32))
    n,force,impulse,last,gap,front,_,rear,_,_,_,maximum,_ = run(
        mask,model,38,'flat',h,trace=trace,anchors=springs,duration=400)
    assert np.isclose(rear,np.quantile(trace.max(axis=0),.95),rtol=1e-12,atol=0)
    # First time the running rear statistic reaches 99% of its final value.
    history = np.quantile(np.maximum.accumulate(trace,axis=0),.95,axis=1)
    t = np.argmax(history>=.99*rear)*h
    vals = (force,impulse,last,gap,front,rear,maximum,*(history[round(end/h)] for end in range(50,400,50)),t)
    return ' '.join(map(str,(*job,np.count_nonzero(springs),n,*(f'{v:.8f}' for v in vals))))


if __name__ == '__main__':
    counts = reduce_scan(sys.argv[1])
    print('scan shift support stiffness step anchored contact force impulse last gap front rear maxRear rear50 rear100 rear150 rear200 rear250 rear300 rear350 time99')
    for scan,mask in [('UNC',variants(data()>1500)[0]),('Halle',strip(counts,52,512))]:
        models = {a:build(mask,a) for a in (0,3)}
        jobs = [(a,edge,k,h) for edge,k in CASES for a in (0,3) for h in (.1,.05)]
        with get_context('fork').Pool(int(os.getenv('BROW_JOBS','4'))) as pool:
            for line in pool.imap(impact,jobs):
                print(scan,line,flush=True)
