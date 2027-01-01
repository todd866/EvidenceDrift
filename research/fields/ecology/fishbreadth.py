"""Access through harvest or receipt in two fisheries. Aggregate constraints only."""
import sys
import numpy as np
from fishroles import read, designs, percent, bound


def metrics(m):
    _, u, a, h, r, g, us, ats, hs, rs, gs, un, atn, hn, rn, gn = m
    both = np.maximum(hs, rs) * np.maximum(hn, rn)
    untried = rs*(1-ats) + rn*(1-atn)
    return dict(harvest_both=hs*hn, use_both=us*un, obtain_both=both,
                added_second=both-hs*hn, added_without_trying_both=both*(1-ats*atn),
                received_untried=np.minimum(1, untried),
                received_untried_and_gave=np.minimum(1, untried)*g,
                received_untried_and_harvested=h*np.minimum(1, untried),
                received_untried_categories=untried)


def report(path):
    rows = read(path)
    for closed in [False, True]:
        m = designs(closed)
        print("use requires harvest or receipt", closed)
        print("measure | mean percent bounds | positive minima | compatible totals")
        for label, cost in metrics(m).items():
            bands = np.array([percent(m, v, cost) for row, v in rows])
            counts = np.array([bound(m, row, cost) for row, v in rows])
            print(label, "%.2f %.2f" % tuple(abs(bands.mean(axis=0))),
                  sum(bands[:, 0] > 1e-6), *counts.sum(axis=0))
            if label == "received_untried":
                print("lower bounds in survey table order", " ".join(
                    f"{abs(x):.2f}" for x in bands[:, 0]))


if __name__ == "__main__":
    report(sys.argv[1])
