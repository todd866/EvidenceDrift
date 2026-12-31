"""Simulated handover exercises. Bits denote two neutral symbols."""
from itertools import product, permutations, combinations

ROLES = ("observation", "plan", "request")
TRIALS = ("100", "010", "010", "001", "001")
ORDERS = tuple(permutations(range(3)))


def responses(order, trials=TRIALS):
    return tuple("".join(row[i] for i in order) for row in trials)


def decode(log, trials=TRIALS, slips=1):
    """All stable permutations consistent with at most slips bad exercises."""
    if len(log) != len(trials) or slips < 0:
        raise ValueError("check response count and slip budget")
    if any(len(row) != 3 or set(row) - set("01") for row in (*log, *trials)):
        raise ValueError("three binary answers per exercise required")
    return [p for p in ORDERS if sum(x != y for x, y in
            zip(log, responses(p, trials))) <= slips]


def verify():
    answers = tuple(map("".join, product("01", repeat=3)))
    checked = 0
    for p in ORDERS:
        log = responses(p)
        assert decode(log) == [p]
        checked += 1
        for i, actual in enumerate(log):
            for replacement in answers:
                if replacement != actual:
                    assert decode(log[:i] + (replacement,) + log[i+1:]) == [p]
                    checked += 1
    # Every shorter design has two permutations with intersecting error balls.
    designs = 0
    for n in range(5):
        for trials in product(answers, repeat=n):
            for a, b in combinations(ORDERS, 2):
                x, y = responses(a, trials), responses(b, trials)
                delta = [i for i in range(n) if x[i] != y[i]]
                if len(delta) <= 2:
                    witness = tuple(y[i] if i in delta[:1] else x[i] for i in range(n))
                    assert {a, b} <= set(decode(witness, trials))
                    break
            else:
                raise AssertionError(trials)
            designs += 1
    return checked, designs


if __name__ == "__main__":
    print(verify())
