"""Longer observation for the free strip, both vertical additions and full mesh."""
import sys
import numpy as np
from browwide import load, geometry, prepare, simulate

if __name__ == '__main__':
    load(sys.argv[1])
    counts = np.load(sys.argv[2],allow_pickle=False)
    print('domain shift step force impulse last gap front maxRear rear50 rear100 rear150 rear200 rear250 rear300 rear350 rear400')
    for domain in ('strip','both','full'):
        mask = geometry(counts,domain)
        for amount in (0,3):
            values = simulate(prepare(mask,amount,8),.1,400)
            print(domain,amount,.1,*(f'{v:.8f}' for v in values),flush=True)
