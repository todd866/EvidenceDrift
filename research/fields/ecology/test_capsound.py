from itertools import combinations
from os import environ
from unittest import TestCase
from PIL import Image
from capsound import FALSE, PREDATOR, F, bounds, fisher


def brute(hits,k,drop):
    # Assign 12 ordered trials to k consecutive blocks in every possible way.
    # Within each block only the number of successes matters.
    from itertools import product
    seen = set()
    for cuts in combinations(range(1,12), k-1):
        widths = tuple(sorted(b-a for a,b in zip((0,)+cuts,cuts+(12,))))
        if widths in seen:
            continue
        seen.add(widths)
        for events in product(*(range(n+1) for n in widths)):
            if sum(events)!=hits:
                continue
            rates = [F(a,b) for a,b in zip(events,widths)]
            for kept in combinations(rates,k-drop):
                yield sum(kept)/(k-drop)


class Sound(TestCase):
    def test_graph(self):
        with Image.open(environ['GRAPH']) as source:
            im = source.convert('L')
        self.assertEqual(im.width,633)
        # Plot baseline y=615, 60% y=115. Start below legend on the left.
        def count(x):
            top = next(y for y in range(100 if x==120 else 50,616)
                       if im.getpixel((x,y))<220)
            return round(12*.6*(615-top)/500)
        self.assertEqual(tuple(map(count,(120,315,500))),FALSE)
        self.assertEqual(tuple(map(count,(190,375,550))),PREDATOR)

    def test_published(self):
        self.assertEqual(round(float(fisher(7,2)),3),.089)
        self.assertEqual(fisher(11,10),1)

    def test_extremes(self):
        for x,y in ((7,2),(11,10)):
            b = list(brute(y,8,0))
            for d in range(3):
                a = list(brute(x,11,d))
                self.assertEqual(bounds(x,y,d),(min(a),max(a),min(b),max(b),
                                  min(a)-max(b),max(a)-min(b)))
        self.assertEqual(bounds(7,2,2)[4],F(7,36))
        self.assertLess(bounds(11,10,0)[4],0)
