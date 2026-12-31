"""Held-out familywise calibration conditional on the Turner S7 coverage design."""
from math import ceil
from pathlib import Path
import sys
import numpy as np
from coverage_null import design, statistics

TAUS = (0., .1, .2)


def cutoff(values):
    # For exchangeable draws the next rank is uniform without ties.
    n = values.shape[1]
    k = ceil(.95*(n+1))
    return np.partition(values,k-1,axis=1)[:,k-1]


def simulate(rng, se, tau, batches):
    for _ in range(batches):
        yield rng.standard_normal((2000,len(se))) * np.sqrt(se**2+tau**2)


def run(path):
    keys, y, se, variants = design(path)
    streams = np.random.SeedSequence(29062026).spawn(6)
    thresholds = []
    for i,tau in enumerate(TAUS):
        training = simulate(np.random.default_rng(streams[i]), se, tau, 10)
        stats = np.hstack([statistics(x,se,variants) for x in training])
        thresholds.append(cutoff(stats))
    print('thresholds: journal pair, complete pair, coverage pair, journal six, coverage six')
    print(np.array(thresholds))
    obs = statistics(y[None,:],se,variants)[:,0]
    print('observed max',obs[-1])
    assert all(obs[-1]<t[-1] for t in thresholds)
    shift = np.array([.20 if k[0]=='des' else 0. for k in keys])
    for i,tau in enumerate(TAUS):
        test = simulate(np.random.default_rng(streams[3+i]),se,tau,20)
        cross = np.zeros(len(TAUS),int)
        null = np.zeros(5,int)
        signal = np.zeros(3,int)
        for x in test:
            scores = statistics(x,se,variants)
            for j,t in enumerate(thresholds):
                cross[j] += (scores[-1]>t[-1]).sum()
            null += (scores>thresholds[i][:,None]).sum(axis=1)
            # Same paired noise. Count only rejection of the named two-sided
            # contrast, never a rejection elsewhere in the family.
            alt = statistics(x+shift,se,variants)
            signal += (alt[:3]>thresholds[i][:3,None]).sum(axis=1)
        assert cross[i]==null[-1]
        print('true tau',tau,'null',null,'max using each training tau',cross,'named pair power',signal)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
