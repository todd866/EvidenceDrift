from itertools import product,combinations
from functools import reduce
from operator import or_
from unittest import TestCase
from shorestock import BITS,solve,menu,choices,np

EXAMPLE = ((3,3),(5,1),(6,2),(6,4),(7,3),(12,4),(12,8))


def direct(events,limit):
    # Grow a connected sequence from C. Track unused stock and all
    # single losses that the particular loading instructions withstand.
    states = {(1,(limit,)*4,15)}
    covers = set()
    for _ in range(3):
        after = set()
        for seen,left,mask in states:
            for g,b in events:
                if not g&seen or g&seen==g:
                    continue
                choices = [range(min(2,n)+1) if b&i else [0] for n,i in zip(left,BITS)]
                for v in product(*choices):
                    possible = sum(i for i,x in zip(BITS,v) if sum(v)-x>=g.bit_count())
                    if possible&mask:
                        stock = tuple(n-x for n,x in zip(left,v))
                        after.add((seen|g,stock,possible&mask))
        covers.update(m for s,_,m in after if s==15)
        states = after
    return covers


class Stock(TestCase):
    def test_instruction_count(self):
        for seed in range(8):
            d = np.random.default_rng(seed).integers(1,8,(4,4))
            m = menu(choices(d,5),3)
            for k in (2,3):
                covers = direct(m,k)
                n = min((n for n in range(1,5) for c in combinations(covers,n)
                         if reduce(or_,c)==15),default=9)
                self.assertEqual(solve(m)[k+7],n)

    def test_example(self):
        self.assertEqual(direct(EXAMPLE,2),{1,2,3,4,8})
        self.assertEqual(solve(EXAMPLE)[9:],(3,3,2))

    def test_star(self):
        # Centre alone must bring two to each of three meetings.
        self.assertEqual(solve(((3,1),(5,1),(9,1)))[1],6)
