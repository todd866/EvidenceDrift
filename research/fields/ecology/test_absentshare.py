from unittest import TestCase
import os
import pymupdf
from absentshare import (TOTAL, CREW, CORPORATE, CRAFT, LAND, DUE, EXTRA,
                         ROTATING, HOURS, WHALE, WCREW, SIZES, F, season,
                         extra, crossing)


class Claims(TestCase):
    def test_source(self):
        with pymupdf.open(os.environ['SOURCE_PDF']) as doc:
            for i,values in ((9,(TOTAL,CREW,CORPORATE,CRAFT,LAND,WHALE,DUE,EXTRA,
                                  ROTATING,HOURS)),(10,(WCREW,*SIZES))):
                words = doc[i].get_text().split()
                for n in values:
                    self.assertIn(f'{n:,}',words)
        self.assertEqual(CREW+EXTRA,DUE)
        self.assertEqual(TOTAL-CREW-CORPORATE-CRAFT-LAND,2)
        self.assertEqual(WHALE-sum(SIZES),2)

    def test_threshold(self):
        self.assertEqual(season(3),(TOTAL,CREW))
        for d in range(-10,11):
            shift = F(d,100)
            k = crossing(shift)
            if k is None:
                self.assertGreaterEqual(F(WCREW,WHALE)+shift,F(1,2))
            else:
                for i in (k-1,k):
                    total,crew = season(i,shift)
                    self.assertEqual(crew*2<total,i==k)
        for kg in (26602,26603):
            total,crew = extra([kg])
            self.assertEqual(crew*2<total,kg==26603)

    def test_counts(self):
        from math import comb
        for n,target in [(3,0),(4,61),(5,243)]:
            count = 0
            for i in range(n+1):
                for j in range(n-i+1):
                    kg = i*SIZES[0]+j*SIZES[1]+(n-i-j)*SIZES[2]
                    if kg>=26603:
                        count += comb(n,i)*comb(n-i,j)
            self.assertEqual(count,target)
