import unittest
from math import hypot
from rimdepth import SERIES, LOWER, threshold, switches, spread, extrema


def independent(a):
    # Enumerate sets of used columns. Keep best and worst subtotal for each.
    state = {0: (0, 0)}
    for row in a:
        nxt = {}
        for mask, (lo, hi) in state.items():
            for j, value in enumerate(row):
                bit = 1 << j
                if mask & bit:
                    continue
                key = mask | bit
                x, y = nxt.get(key, (lo+value, hi+value))
                nxt[key] = (min(x,lo+value), max(y,hi+value))
        state = nxt
    return state[(1 << len(a))-1]


class Contact(unittest.TestCase):
    def test_distance(self):
        for gap in (1, 4, 8):
            for h in range(0,21,4):
                t = threshold(gap,h,35)
                # Independent check at simultaneous contact.
                y = t - (35**2-(12+gap-h)**2)**0.5
                self.assertAlmostEqual(hypot(12-y,h),47)
                self.assertAlmostEqual(hypot(t-y,12+gap-h),35)
                self.assertEqual(switches(t,gap,h,35,4),0)
                self.assertEqual(switches(t+2,gap,h,35,4),1)
                self.assertEqual(switches(t+5,gap,h,35,4),0)
        self.assertEqual(switches(1,10,0,20,4),0)

    def test_assignments(self):
        for n, dm, ds, gm, gs in SERIES + LOWER:
            for p in (1, 2):
                d = spread(n,dm,ds,p)
                g = spread(n,gm,gs,p)
                a = [[sum(switches(x,y,h,35,4) for h in range(0,21,4))
                      for y in g] for x in d]
                self.assertEqual(independent(a),extrema(a))
