"""First requests compatible with Subiaul et al. (2008), experiment 3."""
from itertools import combinations, product
from fractions import Fraction


# Figure 4, rows in Table 2 order. Entries count generous choices per four pairs.
HALVES = ((3, 1), (3, 1), (3, 1), (1, 4))


def extract(text):
    """Classify reported attention means above the scale minimum for each donor."""
    import re
    block = text.split('Table 2 Chimpanzees’ mean attention scores')[1]
    matches = re.findall(r'^(\d\.\d{3}) \(', block.split('\nOverall\n')[0], re.M)
    if len(matches) != 72:
        raise ValueError('Expected two panels of eight sessions plus means')
    return tuple(tuple(int(float(matches[4*j+i]) > 1) +
                       2*int(float(matches[36+4*j+i]) > 1)
                       for j in range(8)) for i in range(4))


def patterns():
    blocks = [tuple(combinations(range(4), n)) for pair in HALVES for n in pair]
    for picks in product(*blocks):
        yield frozenset((i, j) for i in range(4) for j in range(8)
                        if j % 4 in picks[2*i+j//4])


def report(scores):
    print('0 neither, 1 withholding only, 2 giving only, 3 both')
    for row in scores:
        print(*row)
    possibilities = list(patterns())
    print('compatible assignments', len(possibilities))
    for title, periods in [('early', range(4)), ('late', range(4,8)),
                           ('before prompts', range(6)), ('all', range(8))]:
        print(title)
        cells = {(i,j) for i in range(4) for j in periods}
        if title in ('early', 'late'):
            for who in [range(3), [3]]:
                both = {(i,j) for i in who for j in periods if scores[i][j] == 3}
                choices = [len(p & both) for p in possibilities]
                print(f'  both, rows {list(who)}: {min(choices)}..{max(choices)} of {len(both)}')
        for name, codes in [('any', {1,2,3}), ('both', {3}), ('neither', {0}),
                            ('one', {1,2}), ('all', {0,1,2,3})]:
            group = {c for c in cells if scores[c[0]][c[1]] in codes}
            rest = cells-group
            hits = [len(p & group) for p in possibilities]
            print(f'  {name}: {min(hits)}..{max(hits)} of {len(group)}', end='')
            if rest:
                gaps = [Fraction(h, len(group))-Fraction(len(p & rest), len(rest))
                        for h,p in zip(hits, possibilities)]
                print(f'  difference from rest {float(min(gaps)):+.3f}..{float(max(gaps)):+.3f}',end='')
            print()


if __name__ == '__main__':
    import sys
    import pymupdf
    with pymupdf.open(sys.argv[1]) as pdf:
        report(extract(''.join(p.get_text() for p in pdf)))
