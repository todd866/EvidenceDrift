"""Sensitivity to spatial smoothing of initial contact gaps alone."""
import numpy as np
from scipy.ndimage import gaussian_filter
from browproject import build, run, variants, data, SPACING


def smooth(system, width):
    nodes, points, mass, K, elements, slopes, front = system
    x, _, z = nodes[front].T
    depth = np.full((x.max()+1, z.max()+1), np.nan)
    depth[x, z] = points[front, 1]
    assert np.isfinite(depth).all() and len(x) == depth.size
    contour = gaussian_filter(depth, width/SPACING[[0, 2]], mode='reflect')
    # run reads point coordinates only for initial gaps. K and slopes stay fixed.
    contact = points.copy()
    contact[front, 1] = contour[x, z]
    return nodes, contact, mass, K, elements, slopes, front


def main():
    mask = variants(data()>1500)[0]
    print('shift site width step maxNodes peakForce impulse lastForce energyGap frontT frontC rearT rearC maxFT maxFC maxRT maxRC')
    for amount in (0, 3):
        system = build(mask, amount)
        for width in (0, 1, 2):
            pad = smooth(system, width)
            for site in (26, 51, 38):
                for h in (.1, .05):
                    n, *vals = run(mask, pad, site, 'flat', h)
                    print(amount, site, width, h, n, *(f'{r:.8f}' for r in vals), flush=True)


if __name__ == '__main__':
    main()
