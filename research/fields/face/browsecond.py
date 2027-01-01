"""Reapply the oblique impact grid to a second skull at four reconstruction settings."""
from itertools import product
from multiprocessing import get_context
import os
import sys
import numpy as np
from hallefront import adapt, reduce_scan
from browangle import direction, smooth, build, variants, run

SETTINGS = ((52,512),(52,384),(52,640),(54,512))


def strip(counts,level,cut):
    raw = adapt(counts,level,cut)[42:119,15:71,9:17]
    mask = variants(raw>1500)[0]
    assert not mask[:,[0,-1],:].any()
    return mask


def impact(args):
    amount,site,width,angle,h = args
    n,*values = run(mask,systems[amount,width],site,'flat',h,normal=direction(angle))
    return ' '.join(map(str, (*args,n,*(f'{x:.8f}' for x in values))))


if __name__ == '__main__':
    counts = reduce_scan(sys.argv[1])
    print('level cut bricks shift site width angle step maxNodes peakForce impulse lastForce energyGap frontT frontC rearT rearC maxFT maxFC maxRT maxRC')
    for level,cut in SETTINGS:
        mask = strip(counts,level,cut)
        systems = {}
        for amount in (0,3):
            model = build(mask,amount)
            for width in (0,1,2):
                systems[amount,width] = smooth(model,width)
        steps = (.1,.05) if (level,cut)==SETTINGS[0] else (.05,)
        jobs = product((0,3),(38,26,51),(0,1,2),(-15,0,15),steps)
        with get_context('fork').Pool(int(os.getenv('BROW_JOBS','4'))) as pool:
            for line in pool.imap(impact,jobs):
                print(level,cut,mask.sum(),line,flush=True)
