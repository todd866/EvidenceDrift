"""Illustrative repeated agreement and two-population selection. No fitted inputs."""

from fractions import Fraction as F
from itertools import product
from math import exp

HALF = F(1, 2)
M = F(2, 5)
D = F(3, 4)


def pact(raid, owner=HALF, mismatch=M, discount=D, credit=0, loss=6):
    # owner is probability shore holds the surplus given mismatch.
    assert 0 < owner < 1 and 0 < mismatch <= 1 and 0 <= discount < 1
    assert 0 <= credit < 2 and loss >= 0
    cost = 2 - credit
    benefit = 4
    attack = raid > 0
    gain_owner = loss * attack - cost
    gain_guest = benefit - max(raid, 0)
    gains = [q * gain_owner + (1 - q) * gain_guest for q in (owner, 1 - owner)]
    future = [discount * mismatch * g / (1 - discount) for g in gains]
    need = max(cost, raid - benefit)
    return min(future) >= need, attack, future, need


def step(p, score):
    odds = exp(score)
    return p * odds / (1 - p + p * odds)


def history(raid, move, portable, contest, wet=0.001, years=300):
    m = F(move, 100)
    discount = F(9, 10) * (1 if portable else 1 - m)
    share, fallback, _, _ = pact(raid, discount=discount)
    # If feasible, coordinate immediately. Otherwise play the fallback forever.
    fighting = float(M) if fallback and not share else 0
    # Symmetric hazard from encounters. Separate local contests.
    s = 0.02 * (contest + fighting) - 0.004 - wet
    i = 0.02 * (0.35 + fighting) - 0.004
    a = b = 0.5
    for _ in range(years):
        u, v = step(a, s), step(b, i)
        a, b = (1 - float(m)) * u + float(m) * v, float(m) * u + (1 - float(m)) * v
    return share, fighting, a, b, (a + b) / 2, (a + 20 * b) / 21


def main():
    for credit in [0, 1]:
        for q in [HALF, F(4, 5)]:
            for r in [6, 2, -1]:
                ok, attack, values, need = pact(r, owner=q, credit=credit)
                print(
                    "credit, shore ownership, raid payoff, fallback attack, future gains, required, sustainable",
                    credit,
                    q,
                    r,
                    attack,
                    *values,
                    need,
                    ok,
                )
    print("grid counts for (weak, intermediate, strong) sustainability")
    for credit, loss in product((0, 1), (3, 6, 9)):
        outcomes = {}
        for q, m, d in product(range(50, 96, 5), range(5, 51, 5), range(50, 96, 5)):
            flags = tuple(
                int(pact(r, F(q, 100), F(m, 100), F(d, 100), credit, loss)[0])
                for r in (6, 2, -1)
            )
            outcomes[flags] = outcomes.get(flags, 0) + 1
        print(credit, loss, sorted(outcomes.items()))
    print(
        "raid payoff, exchange %, portable, contest, pact, raid rate, shore, inland, equal, 1:20"
    )
    for r, move, portable, c in product(
        [6, 2, -1], [0, 1, 5, 30, 31], [False, True], [0.05, 0.35]
    ):
        ok, f, *v = history(r, move, portable, c)
        print(r, move, int(portable), c, int(ok), f, *(f"{x:.5f}" for x in v))
    for wet in (0, 0.001):
        for c in (0.05, 0.35):
            rows = [
                history(r, m, p, c, wet)
                for r, m, p in product([6, 2, -1], range(1, 41), [False, True])
            ]
            print(
                "wet, contest, histories, equal below half, recovered above half despite equal below",
                wet,
                c,
                len(rows),
                sum(x[-2] < 0.5 - 1e-10 for x in rows),
                sum(x[-2] < 0.5 - 1e-10 and x[-1] > 0.5 + 1e-10 for x in rows),
            )


if __name__ == "__main__":
    main()
