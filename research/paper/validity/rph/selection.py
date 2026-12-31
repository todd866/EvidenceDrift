"""Sharp empirical bounds for the always-selected contrast, using only arm totals."""
from dataclasses import dataclass
from fractions import Fraction
from math import lcm


@dataclass(frozen=True)
class Arm:
    total: int
    selected: int
    events: int

    def __post_init__(self):
        if not (0 <= self.events <= self.selected <= self.total and self.total > 0):
            raise ValueError(self)

    def scale(self, n):
        return self.selected*(n//self.total), self.events*(n//self.total)


def witness(n, a, b, m, upper):
    """Rows and columns are selected success, selected failure, unselected."""
    s, x = a
    t, y = b
    i = min(m, x) if upper else max(0, m-s+x)
    j = max(0, m-t+y) if upper else min(m, y)
    k = min(i, j)
    return ((k, i-k, x-i), (j-k, m-max(i,j), s-x-m+i), (y-j, t-y-m+j, n-s-t+m))


def bounds(left, right, monotone=False):
    """If monotone, selection on the left implies selection on the right."""
    n = lcm(left.total, right.total)
    a, b = left.scale(n), right.scale(n)
    s, t = a[0], b[0]
    if monotone and s > t:
        raise ValueError('incompatible selection rates')
    m = s if monotone else max(0, s+t-n)
    if not m:
        raise ValueError('always-selected population may be empty')
    for upper in (False, True):
        w = witness(n, a, b, m, upper)
        yield Fraction(m,n), Fraction(w[0][1]-w[1][0],m), w


STAR = Arm(330,274,137), Arm(331,313,143)
if __name__ == '__main__':
    for mode in (False, True):
        for mass, effect, table in bounds(*STAR, monotone=mode):
            print(mode, mass, float(mass), effect, float(effect), table)
