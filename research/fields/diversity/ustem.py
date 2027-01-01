"""Refit the same simulated segments with long EM runs and no rate ceiling."""

import ctypes as ct
import numpy as np
from pathlib import Path


def solver(lib):
    fn = ct.CDLL(str(Path(lib).resolve())).mixture
    ar = np.ctypeslib.ndpointer(np.float64, 1, flags="C_CONTIGUOUS")
    fn.argtypes = [ct.c_int, ar, ar]
    fn.restype = None

    def solve(x):
        assert len(x) > 0 and np.all(x > 0)
        out = np.zeros(5)
        fn(len(x), np.ascontiguousarray(x, dtype=float), out)
        return out

    return solve
