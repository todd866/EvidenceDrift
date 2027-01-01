"""Whole-field histories on matched bone elements. Local intermediate arrays only."""
import ctypes as ct
from pathlib import Path
import sys
import numpy as np
from browwide import (load,prepare,geometry,reduce_scan,simulate,CORNERS,SPACING,
                      shape,strain)


def sampler(lib):
    fn = ct.CDLL(lib).sample
    def ptr(t):
        return np.ctypeslib.ndpointer(dtype=t,flags='C_CONTIGUOUS')
    fn.argtypes = [ct.c_int,ptr(np.int32),ptr(float),ptr(float),ptr(float),ct.c_double]
    fn.restype = None
    return fn


def mesh(mask):
    cells = np.argwhere(mask)
    nodes,inverse = np.unique((cells[:,None,:]+CORNERS).reshape(-1,3),axis=0,return_inverse=True)
    return cells,nodes,inverse.reshape(-1,8).astype(np.int32)


def gradients(delta,elements):
    b = strain(np.zeros(3),SPACING)
    return np.ascontiguousarray(delta[elements]@np.array([b[0,0::3],b[2,2::3]]).T)


def collect(lib,counts,out):
    load(lib)
    sample = sampler(lib)
    mask = geometry(counts,'full')
    cells,nodes,elements = mesh(mask)
    np.save(out/'cells.npy',cells)
    for amount,taper in [(0,8),(3,8),(3,4),(3,12)]:
        slopes = gradients(shape(nodes,amount,taper),elements)
        model = prepare(mask,amount,taper)
        for h in ((.1,.2) if taper==8 else (.1,)):
            peak = np.zeros((len(cells),3))
            def observe(i,u):
                sample(len(cells),elements,slopes,u,peak,h*(.5 if i in (0,round(200/h)) else 1))
            checks = simulate(model,h,observe=observe)
            np.save(out/f'{amount}_{taper}_{h}.npy',peak)
            print(amount,taper,h,*(f'{v:.8f}' for v in checks),flush=True)


if __name__ == '__main__':
    out = Path(sys.argv[3])
    counts = reduce_scan(sys.argv[2])
    np.save(out/'counts.npy',counts)
    collect(sys.argv[1],counts,out)
