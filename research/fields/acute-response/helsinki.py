"""CD006237.pub4, Knekt 2013 rows vs Knekt 2008 Fig 1 and Table 3."""
from contextlib import redirect_stdout
from io import StringIO
from math import sqrt

with redirect_stdout(StringIO()):
    from absence import g

# Short, long, solution per contrast. No shared controls in lower bound.
for visit, active, absence in [
    (12, (91, 115, 45), (34, 38, 13)),
    (60, (79, 106, 39), (23, 29, 13)),
]:
    s, l, _ = active  # symptoms and work functioning
    a, b, c = absence
    print(visit, "months, active excess", s+l-161,
          "absence if split", a+b+2*c)
    assert s+l > 161 >= a+b+2*c

def interval(*args):
    d, v = g(*args)
    return tuple(round(x, 2) for x in (d, d-1.96*sqrt(v), d+1.96*sqrt(v)))

# 9.4, month 12. The alternative is a scale diagnostic ONLY.
assert [round(x, 1) for x in (.97, .87, 1.02)] == [1, .9, 1]
for mean, sd, n, published in [
    (9.5, 1, 91, (-1.19, -1.58, -.81)),
    (12.6, .9, 115, (2.04, 1.62, 2.45)),
]:
    actual = interval(mean, sd, n, 10.7, 1, 45)
    assert actual == published
    hypothetical = interval(mean, sd*sqrt(n), n, 10.7, sqrt(89), 45)
    assert hypothetical[1] < 0 < hypothetical[2]
    print(n, "published", actual, "hypothetical", hypothetical)
