import gzip
import json
import shutil
import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from evaluation.interval_claims import boxes, checks, compile_batch, scan


def xml(t):
    return f'<article><front><article-meta><article-id pub-id-type="pmid">132</article-id></article-meta></front><body><p id="p1">{t}</p></body></article>'.encode()


class Intervals(unittest.TestCase):
    def test_rounding(self):
        self.assertEqual(
            boxes(["-0.1", "0.00", ".50"]), (200, [(-30, -10), (-1, 1), (99, 101)])
        )
        self.assertFalse(checks("OR", ["1.0", "1.05", "1.7"], None))
        self.assertFalse(checks("OR", ["0.80", "0.51", "1.27"], ("=", ".05")))
        self.assertFalse(checks("OR", ["0.80", "0.51", "1.00"], ("=", ".015")))
        self.assertFalse(checks("SMD", ["1.01", "0.00", "2.00"], None))
        self.assertIn("off_center_high", checks("SMD", ["1.02", "0.00", "2.00"], None))

    def test_labels(self):
        _, _, rows = scan(
            xml(
                "OR = 0.80, 95%CI = 0.51–1.27, <italic>P</italic> = .015. SMD = −1.30 (95% CI: −1.62 to −0.98), P = 0.8; χ2 = 2. SMD: 2.57, 95% CI [1.22, 3.92], P = 1e-4."
            )
        )
        self.assertEqual(len(rows), 3)
        self.assertIn("inside_significant", rows[0]["flags"])
        self.assertEqual(rows[1]["values"], ("-1.30", "-1.62", "-0.98"))
        self.assertIsNone(rows[1]["p"])
        self.assertIsNone(rows[2]["p"])
        self.assertEqual(
            scan(xml("OR = .80, 90% CI [.51,1.27]. HR = 1, 95% CI .4–2.0e-5."))[2], []
        )

    def test_lean_batch(self):
        text = """SMD = 1.85, 95% CI[0.87,2.82], P &lt; 0.00001.
        SMD = -2.14, 95% CI: 2.98 to -1.29.
        OR = 0.80, 95%CI = 0.51–1.27, P = .015.
        SMD: 3.69, 95% CI: 0.58 to 7.96, P = 0.0905.
        MD = 5.16, 95% CI 2.95–4.26. MD = 0.4, 95% CI 0.6–1.2.
        MD = 2.0, 95% CI 0.0–3.0."""
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            f, g = root / "a", root / "b.gz"
            f.write_bytes(xml(text))
            g.write_bytes(gzip.compress(xml(text)))
            self.assertEqual(compile_batch([g, f], root), (1, 1, 7, 8))
            rows = json.loads((root / "receipts.json").read_bytes())["rows"]
            self.assertEqual(rows[0]["anchor"], "p1")
            self.assertEqual(len({tag for r in rows for tag in r["flags"]}), 8)
            f.write_bytes(xml("different"))
            with self.assertRaises(ValueError):
                compile_batch([f, g], root)
            if not shutil.which("lean"):
                self.skipTest("Lean unavailable")
            subprocess.run(
                ["lean", root / "Intervals.lean"],
                cwd=Path(__file__).resolve().parents[1],
                timeout=60,
                check=True,
            )
