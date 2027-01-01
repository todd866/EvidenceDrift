"""Match the rear material across the three segmentations at level 52."""
from itertools import product
from multiprocessing import get_context
import os
import sys
import numpy as np
from browsecond import strip, reduce_scan, run, direction, build, smooth


def rear(mask):
    return {(x, mask.shape[1]-1-mask[x,::-1,z].argmax(), z)
            for x in range(34,42) for z in range(2,6)}


def simulate(args):
    amount,width,angle = args
    ids,peak = run(mask,systems[amount,width],38,'flat',.05,
                   normal=direction(angle),return_peaks=True)
    locations = list(map(tuple,np.argwhere(mask)[ids[32:]]))
    assert set(locations) == rear(mask)
    values = peak[32:,0]
    kept = values[[x in shared for x in locations]]
    results = [np.quantile(values,.95),np.quantile(kept,.95),np.mean(kept),max(kept)]
    return ' '.join(map(str,(*args,len(kept),*(f'{x:.8f}' for x in results))))


if __name__ == '__main__':
    counts = reduce_scan(sys.argv[1])
    masks = {cut:strip(counts,52,cut) for cut in (384,512,640)}
    shared = set.intersection(*(rear(m) for m in masks.values()))
    print('cut shift width angle commonCount full95 common95 commonMean commonMax')
    for cut,mask in masks.items():
        systems = {}
        for amount in (0,3):
            model = build(mask,amount)
            for width in (0,1,2):
                systems[amount,width] = smooth(model,width)
        with get_context('fork').Pool(int(os.getenv('BROW_JOBS','4'))) as pool:
            for line in pool.imap(simulate,product((0,3),range(3),(-15,0,15))):
                print(cut,line,flush=True)
