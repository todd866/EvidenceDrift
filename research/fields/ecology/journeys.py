"""Sensitivity to an assumed two-zone isotope contrast, in per mille."""

import numpy as np

from grazers import data


def tolerances(a, dc, do, smooth=False):
    # Minimise the largest residual adjacent step. A round trip begins
    # and ends in the same zone and visits the other on one interior block.
    steps = np.diff(a[:, 1:], axis=0)

    def cost(move):
        return np.abs(steps - move[:, None] * np.array([dc, do])).max()

    stay = cost(np.zeros(len(steps)))
    costs = []
    for start in range(1, len(a) - 1):
        for end in range(start + 1, len(a)):
            zone = np.zeros(len(a))
            zone[start:end] = 1
            if smooth:
                zone = np.convolve(zone, [0.25, 0.5, 0.25], mode="same")
            for sign in (-1, 1):
                move = np.diff(zone) * sign
                costs.append(cost(move))
                # Independent check of which edges pay the two switches.
                if smooth:
                    corrected = a[:, 1:] - zone[:, None] * sign * np.array([dc, do])
                    np.testing.assert_allclose(
                        np.abs(np.diff(corrected, axis=0)).max(), costs[-1], atol=1e-10
                    )
                    continue
                change = steps.copy()
                change[start - 1] -= sign * np.array([dc, do])
                change[end - 1] += sign * np.array([dc, do])
                assert costs[-1] == np.abs(change).max()
    return stay, min(costs)


def run():
    toy = np.array([[0, 0, 0], [1, 2, -1], [2, 2, -1], [3, 0, 0]], float)
    assert tolerances(toy, 2, -1) == (2, 0)
    assert tolerances(toy, 2, 1) == (2, 2)
    assert tolerances(toy * 0, 2, 1) == (0, 2)
    teeth = data()
    print(
        "C O | median stay and trip caps | trip smaller tied larger | at cap 1: stay only, trip only, both, neither"
    )
    for ref in (True, False):
        subset = [a for g, a in teeth if (g == "Redunca") == ref and len(a) >= 4]
        print("reedbuck" if ref else "other", len(subset))
        for smooth in (False, True):
            print("smoothed" if smooth else "abrupt")
            for c in (1, 2, 3):
                for o in (-1, 0, 1):
                    stay, trip = np.array(
                        [tolerances(a, c, o, smooth) for a in subset]
                    ).T
                    delta = trip - stay
                    x, y = stay <= 1, trip <= 1
                    print(
                        c,
                        o,
                        *(f"{np.median(v):.3f}" for v in (stay, trip)),
                        *(
                            int(sum(m))
                            for m in (
                                delta < -1e-10,
                                abs(delta) <= 1e-10,
                                delta > 1e-10,
                                x & ~y,
                                y & ~x,
                                x & y,
                                ~x & ~y,
                            )
                        ),
                    )


if __name__ == "__main__":
    run()
