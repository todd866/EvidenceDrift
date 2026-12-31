"""Exhaustive boundary shifts with a fixed number of retrieved source words."""
from collections import Counter
from itertools import chain
import sys
from scope_rank import Blocks, QUESTIONS, rank
from scope_pair import locate


def targets(blocks):
    positive, caveat = locate(blocks)
    spans = [[], []]
    start = 0
    for i,b in enumerate(blocks):
        if i in positive:
            a = next(j for j in range(len(b)-1) if b[j:j+2] == ('at','least'))
            assert b[a:a+2] == ('at', 'least')
            end = b.index('placebo', b.index('superior', a)) + 1
            spans[0].append(set(range(start+a, start+end)))
        if i in caveat:
            a = b.index('two')
            end = len(b) - int(b[-1] == '1')
            spans[1].append(set(range(start+a, start+end)))
        start += len(b)
    if len(positive) not in (1,2) or len(caveat) != 1:
        raise ValueError('Review anchors')
    return spans


def retrieve(words, width, offset, budget, questions):
    cuts = sorted({0, *range(offset, len(words), width), len(words)})
    chunks = [words[a:b] for a,b in zip(cuts, cuts[1:])]
    for q in questions:
        taken = set()
        for i in rank(chunks, q):
            taken.update(range(cuts[i], min(cuts[i+1], cuts[i]+budget-len(taken))))
            if len(taken) == budget:
                break
        if len(taken) != budget:
            raise ValueError('Insufficient matching text for fixed budget')
        yield taken


def sweep(raw, width=80, budget=240):
    p = Blocks()
    p.feed(raw.decode('utf8'))
    p.close()
    words = tuple(chain.from_iterable(p.blocks))
    pos, neg = targets(p.blocks)
    print('span lengths', [len(s) for s in pos], [len(s) for s in neg])
    counts = [Counter() for q in QUESTIONS]
    for offset in range(width):
        for row, taken in zip(counts, retrieve(words, width, offset, budget, QUESTIONS)):
            a = any(s <= taken for s in pos)
            b = any(s <= taken for s in neg)
            row[2*a+b] += 1
    for row in counts:
        assert sum(row.values()) == width
        print(*(row[k] for k in (2,1,3,0)))


if __name__ == '__main__':
    sweep(sys.stdin.buffer.read())
