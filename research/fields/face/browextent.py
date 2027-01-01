"""Largest strain reached by k rear elements concurrently or at any times."""
from itertools import product
from multiprocessing import get_context
import os
import sys
import numpy as np
from browmatched import rear
from browsecond import strip, reduce_scan, run, direction, build, smooth, variants
from browpairs import data


def ranks(trace):
    ever = np.sort(trace.max(axis=0))[::-1]
    simultaneous = np.sort(trace,axis=1).max(axis=0)[::-1]
    assert (simultaneous <= ever).all() and ever[0] == simultaneous[0]
    return ever, simultaneous


def simulate(args):
    amount,width,angle,h = args
    trace = np.empty((round(200/h)+1,32))
    ids,peak = run(mask,systems[amount,width],38,'flat',h,
                   normal=direction(angle),return_peaks=True,trace=trace)
    np.testing.assert_array_equal(trace.max(axis=0),peak[32:,0])
    locations = list(map(tuple,np.argwhere(mask)[ids[32:]]))
    assert set(locations) == rear(mask)
    groups = [trace]
    if cut:
        groups.append(trace[:,[x in shared for x in locations]])
    for_report = []
    for group in groups:
        for name,values in zip(('ever','together'),ranks(group)):
            for_report.append(' '.join(map(str,(cut,*args,len(values),name,
                                              *(f'{x:.10f}' for x in values)))))
    return '\n'.join(for_report)


if __name__ == '__main__':
    counts = reduce_scan(sys.argv[1])
    masks = {cut:strip(counts,52,cut) for cut in (640,512,384)}
    shared = set.intersection(*(rear(m) for m in masks.values()))
    masks[0] = variants(data()>1500)[0]
    print('cut shift width angle step n type strains_by_rank')
    for cut,mask in masks.items():
        systems = {}
        for amount in (0,3):
            model = build(mask,amount)
            for width in (0,1,2):
                systems[amount,width] = smooth(model,width)
        steps = (.05,.1) if cut == 640 else (.05,)
        with get_context('fork').Pool(int(os.getenv('BROW_JOBS','4'))) as pool:
            for lines in pool.imap(simulate,product((0,3),range(3),(-15,0,15),steps)):
                print(lines,flush=True)
