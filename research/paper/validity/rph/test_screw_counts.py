from itertools import product
from unittest import TestCase
from scipy.stats import mannwhitneyu
from screw_counts import MIS, OPEN, patterns, rank_test


class Screws(TestCase):
    def test_small_assignments(self):
        for count in (2, 3, 4):
            expected = {tuple(sorted(v, reverse=True))
                        for v in product(range(3), range(3), range(4), range(4))
                        if sum(v[:2]) == 2 and sum(v[2:]) == 3 and
                        sum(x > 0 for x in v) == count}
            self.assertCountEqual(patterns(((2,2,2),(3,2,3)), count), expected)

    def test_rank_and_extrema(self):
        x, y = patterns(MIS, 20), patterns(OPEN, 16)
        self.assertEqual((len(x),len(y)), (278,1075))
        for correction, count in enumerate((1979,1845)):
            p = rank_test(x, y, correction)
            i,j = ((p >= .0945) & (p < .0955)).nonzero()
            self.assertEqual(len(i), count)
            for a,b in [(0,0), (1,47), (16,571), (277,1074)]:
                z = mannwhitneyu(x[a], y[b], method="asymptotic",
                                 use_continuity=bool(correction))
                self.assertAlmostEqual(z.pvalue, p[a,b], places=12)
            for threshold, limits in [(2,(-327,0)), (3,(-357,72))]:
                diffs = [(27*sum(k >= threshold for k in x[a]) -
                          48*sum(k >= threshold for k in y[b]), max(x[a][0],y[b][0]))
                         for a,b in zip(i,j)]
                self.assertEqual((min(diffs)[0],max(diffs)[0]), limits)
                if threshold == 3:
                    self.assertEqual(min(cap for d,cap in diffs if d > 0), 8)

    def test_lean_examples(self):
        for x,y,sign in [
            ([3]+[2]*15+[1]*4, [5]+[4]*6+[3,2]+[1]*7, -1),
            ([4]+[3]*7+[1]*12, [8,8,3,3]+[2]*7+[1]*5, 1),
        ]:
            self.assertEqual((sum(x), sum(y)), (37,41))
            self.assertGreater(sign*(sum(k>=3 for k in x)*27-sum(k>=3 for k in y)*48), 0)
            self.assertEqual(round(float(mannwhitneyu(x+[0]*28,y+[0]*11,
                                                       use_continuity=False).pvalue),3), .095)


class CitationTest(TestCase):
    def test_group(self):
        from citation_groups import verify_group
        xml = """<article><body><p>Target claim.<xref ref-type="bibr" rid="A">1</xref>
          <xref ref-type="bibr" rid="B">2</xref> Another claim.</p></body>
          <ref id="A"><pub-id>123</pub-id></ref><ref id="B"><pub-id>456</pub-id></ref></article>"""
        mapping = {"A":"123","B":"456"}
        self.assertTrue(verify_group(xml, "Target claim", mapping))
        for phrase, links in [("Another claim", mapping), ("Target claim", {"A":"123"}),
                              ("Target claim", {"A":"123","B":"654"})]:
            with self.assertRaises(ValueError):
                verify_group(xml, phrase, links)
