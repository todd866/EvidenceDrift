"""Audit an edition, then enumerate hypothetical contest schedules independently."""
import hashlib
import itertools
import re
import sys
from fractions import Fraction
from pathlib import Path

SHA = "ebc87f4a13c0bddd378bea9adee501d3312962beba2c3092a480b0fc0a5df774"
# Editorial grouping of narrative references by occasion, not by individual.
SCENES = {"Hapaee": [8806, 8810], "Tongataboo afternoon": [10251, 10292, 10304],
          "Tongataboo dances": [10444], "prince": [11575], "Eooa": [11858]}
HEADINGS = [235, 261, 8703, 9645]


def audit(raw):
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError("Check edition and line endings before coding")
    hits = [n for n, line in enumerate(raw.decode().splitlines(), 1)
            if re.search(r'boxi|boxer|pugilis', line, re.I)]
    if hits != sorted(HEADINGS + sum(SCENES.values(), [])):
        raise ValueError(hits)
    return hits


def schedule(bits, retain):
    # Two sides. Each replacement has never entered before.
    current = [0, 1]
    wins, losses = [0]*(2*len(bits)), [0]*(2*len(bits))
    for k, side in enumerate(bits):
        wins[current[side]] += 1
        losses[current[1-side]] += 1
        for i in range(2):
            if retain != ('winner' if side == i else 'loser'):
                current[i] = 2*(k+1)+i
    return wins, losses


def measures(wins, losses):
    starts = [w+l for w, l in zip(wins, losses)]
    return (sum(x > 0 for x in starts), max(starts), max(wins),
            sum(x*(x-1)//2 for x in starts),
            sum(x*(x-1)//2 for x in losses), sum(w*l for w,l in zip(wins, losses)))


def mean(n, retain):
    rows = [measures(*schedule(bits, retain))
            for bits in itertools.product(range(2), repeat=n)]
    return tuple(Fraction(sum(v), len(rows)) for v in zip(*rows))


if __name__ == '__main__':
    print("Matching lines", audit(Path(sys.argv[1]).read_bytes()))
    for scene, lines in SCENES.items():
        print(scene, lines)
    print("bouts retain entrants maxStarts maxWins startPairs lossPairs winLossPairs")
    for n in (4, 8, 12):
        for rule in ('neither', 'winner', 'loser'):
            print(n, rule, *mean(n, rule))
