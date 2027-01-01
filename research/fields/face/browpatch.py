"""Simultaneous face-connected sets of rear elements, with and without deeper paths."""
from itertools import product
from multiprocessing import get_context
import os
import sys
import numpy as np
from scipy.ndimage import label
from browmatched import rear
from browsecond import strip, reduce_scan, run, direction, build, smooth, variants
from browpairs import data


def largest(grid, coords, active, selected):
    grid.fill(False)
    grid[tuple(coords[active].T)] = True
    components,_ = label(grid)
    ids = components[tuple(coords[selected].T)]
    return int(np.bincount(ids,minlength=2)[1:].max())


def measures(trace,coords,selected,threshold):
    # The first 32 elements are the rear panel. Only selected elements count.
    grid = np.zeros(tuple(coords.max(axis=0)+1),bool)
    hot = trace>threshold
    out = [int(hot[:,selected].sum(axis=1).max())]
    for width in (32,len(coords)):
        states = np.unique(np.packbits(hot[:,:width],axis=1),axis=0)
        active = np.unpackbits(states,axis=1,count=width).astype(bool)
        best = 0
        for row in active:
            if row[selected].sum() > best:
                best = max(best,largest(grid,coords[:width],row,selected))
        out.append(best)
    return out


def simulate(args):
    amount,width,angle,h = args
    trace = np.empty((round(200/h)+1,32+len(extra)))
    ids,peak = run(mask,systems[amount,width],38,'flat',h,normal=direction(angle),
                   return_peaks=True,trace=trace,extra_ids=extra)
    np.testing.assert_array_equal(trace.max(axis=0),peak[32:,0])
    coords = np.argwhere(mask)[ids[32:]]
    assert len(np.unique(coords,axis=0)) == len(coords)
    assert set(map(tuple,coords[:32])) == rear(mask)
    groups = [np.arange(32)]
    if cut:
        groups.append(np.array([i for i,x in enumerate(coords[:32]) if tuple(x) in shared]))
    coords -= coords.min(axis=0)
    lines = []
    for group in groups:
        for threshold in (.01,.0117,.012,.014):
            values = measures(trace,coords,group,threshold)
            lines.append(' '.join(map(str,(cut,*args,len(coords),len(group),threshold,*values))))
    return '\n'.join(lines)


if __name__ == '__main__':
    counts = reduce_scan(sys.argv[1])
    masks = {cut:strip(counts,52,cut) for cut in (640,512,384)}
    shared = set.intersection(*(rear(m) for m in masks.values()))
    masks[0] = variants(data()>1500)[0]
    print('cut shift width angle step volumeElements targets threshold total rearPath volumePath')
    for cut,mask in masks.items():
        systems = {}
        for amount in (0,3):
            model = build(mask,amount)
            for width in (0,1,2):
                systems[amount,width] = smooth(model,width)
        surface = rear(mask)
        extra = [i for i,(x,y,z) in enumerate(np.argwhere(mask))
                 if 33<=x<=42 and 1<=z<=6 and (x,y,z) not in surface]
        steps = (.05,.1) if cut == 640 else (.05,)
        with get_context('fork').Pool(int(os.getenv('BROW_JOBS','4'))) as pool:
            for lines in pool.imap(simulate,product((0,3),range(3),(-15,0,15),steps)):
                print(lines,flush=True)
