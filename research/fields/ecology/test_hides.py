"""Re-read IV-2 by page geometry and cross-check ranks with exact U tails."""

from hashlib import sha256
from subprocess import check_output
import unittest
from math import dist
import pymupdf
from scipy.stats import mannwhitneyu
from hides import URL, PIN


class Positions(unittest.TestCase):
    def test_positions(self):
        raw = check_output(["curl", "-fsSL", "--retry", "2", URL])
        self.assertEqual(sha256(raw).hexdigest(), PIN)
        pdf = pymupdf.open(stream=raw, filetype="pdf")

        def points(pages):
            out = {}
            for i in pages:
                words = pdf[i].get_text("words")
                for x, y, _, _, s, *rest in words:
                    if s != "IV-2":
                        continue
                    cells = [w[4] for w in sorted(words) if abs(y - w[1]) < 1]
                    out[cells[0]] = (
                        "spatulate" in cells,
                        tuple(map(float, cells[-3:])),
                    )
            return out

        marks = points([8])
        self.assertEqual(list(marks), ["G22-101"])
        point = marks["G22-101"][1]
        tools = points([6, 7])
        self.assertEqual(len(tools), 14)
        for omit, expected in [
            (set(), 125 / 3432),
            ({"G22-312"}, 118 / 1716),
            ({"G22-303"}, 118 / 1716),
            ({"G22-312", "G22-303"}, 106 / 792),
        ]:
            samples = [[], []]
            for k, (spat, p) in tools.items():
                if k not in omit:
                    samples[int(spat)].append(dist(point, p))
            result = mannwhitneyu(
                samples[1], samples[0], alternative="less", method="exact"
            )
            self.assertAlmostEqual(result.pvalue, expected)
