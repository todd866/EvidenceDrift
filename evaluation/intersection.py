"""Sharp binary outcome bounds conditional on two one-way margins and overlap size."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Margin:
    total: int
    a: int
    b: int

    def __post_init__(self):
        if not (0 <= self.a <= self.total and 0 <= self.b <= self.total):
            raise ValueError("invalid margins")

    def bounds(self):
        return max(0, self.a + self.b - self.total), min(self.a, self.b)

    def witness(self, x):
        cells = (x, self.a - x, self.b - x, self.total + x - self.a - self.b)
        if min(cells) < 0:
            raise ValueError("impossible overlap")
        return cells


@dataclass(frozen=True)
class Arm:
    events: Margin
    others: Margin

    def bounds(self, k):
        a, b = self.events.bounds()
        c, d = self.others.bounds()
        lo, hi = max(a, k - d), min(b, k - c)
        return (lo, hi) if lo <= hi else None

    def witness(self, k, x):
        return self.events.witness(x), self.others.witness(k - x)


TREATED = Arm(Margin(432, 218, 247), Margin(3304 - 432, 1525 - 218, 1131 - 247))
CONTROL = Arm(Margin(558, 306, 317), Margin(3305 - 558, 1515 - 306, 1151 - 317))


def gap(k, left=TREATED, right=CONTROL):
    a, b = left.bounds(k), right.bounds(k)
    if a is None or b is None or k <= 0:
        return None
    return a[0] - b[1], a[1] - b[0]


if __name__ == "__main__":
    for arm in [TREATED, CONTROL]:
        for x in arm.bounds(500):
            print(x, arm.witness(500, x))
    sizes = [k for k in range(1, 3305) if (pair := gap(k)) and pair[0] < 0 < pair[1]]
    print(min(sizes), max(sizes), len(sizes))
