"""Fixed contact footprint with a tilted frictionless plane."""
from itertools import product
from multiprocessing import get_context
import os
import numpy as np
from browpad import smooth, build, data, variants, run


def direction(degrees):
    a = np.radians(degrees)
    return np.array([np.sin(a), np.cos(a), 0.])


def simulate(args):
    amount, site, width, angle, step = args
    n, *vals = run(mask, systems[amount,width], site, 'flat', step, normal=direction(angle))
    return ' '.join(map(str, (*args, n, *(f'{x:.8f}' for x in vals))))


if __name__ == '__main__':
    mask = variants(data()>1500)[0]
    systems = {}
    for amount in (0,3):
        model = build(mask, amount)
        for width in (0,1,2):
            systems[amount,width] = smooth(model,width)
    print('shift site width angle step maxNodes peakForce impulse lastForce energyGap frontT frontC rearT rearC maxFT maxFC maxRT maxRC')
    jobs = product((0,3),(38,26,51),(0,1,2),(-15,0,15),(.1,.05))
    with get_context('fork').Pool(int(os.getenv('BROW_JOBS','4'))) as pool:
        for line in pool.imap(simulate,jobs):
            print(line,flush=True)
