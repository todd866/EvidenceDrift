"""Distance from the 45 potential contact nodes by steps between touching bricks."""
from pathlib import Path
import sys
import numpy as np
from scipy.ndimage import binary_dilation
from browfield import mesh
from fieldcompare import zones, data


def rings(cells):
    mask = np.zeros((143,212,87),dtype=bool)
    mask[tuple(cells.T)] = True
    xyz,nodes,elements = mesh(mask)
    np.testing.assert_array_equal(xyz,cells)
    x,y,z = nodes.T
    front = np.full((144,88),213)
    np.minimum.at(front,(x,z),y)
    candidate = (y==front[x,z])&(abs(x-72)<=4)&(abs(z-34)<=2)
    assert candidate.sum()==45
    touch = candidate[elements].any(axis=1)
    graph = np.zeros_like(mask)
    graph[tuple(cells[touch].T)] = True
    result = np.full(len(cells),4)
    for d in range(4):
        result[(result==4)&graph[tuple(cells.T)]] = d
        graph = binary_dilation(graph,structure=np.ones((3,3,3)),mask=mask)
    return result


def report(root):
    cells = np.load(root/'cells.npy')
    regions = zones(cells)
    r = rings(cells)
    print('distance front inside rear above below sides outside')
    for d in range(5):
        print(d,*[((r==d)&m).sum() for name,m in regions.items() if name!='all'])
    for h,taper in [(.1,8),(.2,8),(.1,4),(.1,12)]:
        a,b = data(root,h,taper)
        print('step',h,'taper',taper)
        for i in [0,1]:
            print('TC'[i], 'min_distance n original_max projected_max pct_change_in_top_means_1_10_100_1000_all')
            for d in range(5):
                x,y = (np.sort(v[r>=d,i])[::-1] for v in (a,b))
                change = [100*(y[:k].sum()/x[:k].sum()-1) for k in (1,10,100,1000,len(x))]
                print(d,len(x),f'{x[0]:.8f} {y[0]:.8f}',*(f'{v:.3f}' for v in change))


if __name__ == '__main__':
    report(Path(sys.argv[1]))
