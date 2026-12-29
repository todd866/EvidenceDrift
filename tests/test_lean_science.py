import random
import unittest

from evaluation.lean_science import decode, encode

MAX_ID, VALID_MASKS = (1 << 32) - 1, (0, 1, 2, 3, 6, 7, 10, 11, 14, 15)


class TestLeanScience(unittest.TestCase):
    def test_empty_boundaries_and_valid_masks(self):
        self.assertEqual(decode(encode({}, {})), ({}, {}))
        edges = {5: [], 1: list(range(2, 12)), MAX_ID: [1]}
        flags = {(1, 2 + i): m for i, m in enumerate(VALID_MASKS)}
        got_e, got_f = decode(encode(edges, flags))
        self.assertEqual(
            (list(got_e), got_e),
            ([1, 5, MAX_ID], {1: list(range(2, 12)), 5: [], MAX_ID: [1]}),
        )
        self.assertEqual(got_f, {k: v for k, v in flags.items() if v})

    def test_canonical_order_and_zero_masks(self):
        e1, f1 = (
            {30: [9, 2], 10: [], 20: [5, 1, 3]},
            {(30, 2): 15, (20, 5): 0, (20, 1): 1},
        )
        e2, f2 = {10: [], 20: [1, 3, 5], 30: [2, 9]}, {(20, 1): 1, (30, 2): 15}
        b1, b2 = encode(e1, f1), encode(e2, f2)
        self.assertTrue(isinstance(b1, bytes) and b1 == b2)
        got_e, got_f = decode(b1)
        self.assertEqual((list(got_e), got_e, got_f), ([10, 20, 30], e2, f2))

    def test_deterministic_random_roundtrip(self):
        rng = random.Random(20261229)
        for _ in range(30):
            sources = rng.sample(range(1, 500), rng.randint(0, 12))
            edges, flags = {}, {}
            for s in sources:
                edges[s] = cites = rng.sample(
                    [x for x in range(1, 500) if x != s], rng.randint(0, 8)
                )
                for c in cites:
                    if rng.random() < 0.7:
                        flags[(s, c)] = rng.choice(VALID_MASKS)
            got_e, got_f = decode(encode(edges, flags))
            self.assertEqual(
                (list(got_e), got_e),
                (sorted(edges), {k: sorted(v) for k, v in sorted(edges.items())}),
            )
            self.assertEqual(got_f, {k: v for k, v in flags.items() if v})

    def test_invalids_raise_value_error(self):
        bad = [
            ({0: []}, {}),
            ({-1: []}, {}),
            ({MAX_ID + 1: []}, {}),
            ({1: [0]}, {}),
            ({1: [-2]}, {}),
            ({1: [MAX_ID + 1]}, {}),
            ({7: [7]}, {}),
            ({1: [2, 2]}, {}),
            ({1: [2]}, {(1, 3): 0}),
            ({1: [2]}, {(1, 3): 1}),
            ({1: []}, {(1, 2): 1}),
            ({}, {(1, 2): 1}),
            *[({1: [2]}, {(1, 2): m}) for m in (-1, 4, 5, 8, 9, 12, 13, 16, 255)],
        ]
        for edges, flags in bad:
            with self.subTest(edges=edges, flags=flags), self.assertRaises(ValueError):
                encode(edges, flags)
        blob = encode({1: [2, 3]}, {(1, 2): 6})
        for bad_blob in (blob[:-1], blob + b"\x00"):
            self.assertRaises(ValueError, decode, bad_blob)


class ClaimTests(unittest.TestCase):
    def test_edition_selectors(self):
        from defusedxml import ElementTree as ET
        from evaluation.citation_claim import Allocation, extract

        primary = ET.fromstring(
            """<article><sec id="Sec3"><p id="Par14">two sets of animal experiments, 20 in each set.</p></sec><sec id="Sec4"><p id="Par15">The second set of animals was randomly divided into five groups: (1) A (n = 5), (2) B (n = 5), (3) C (n = 5), (4) D (n = 5), (5) E (n = 5). The mode</p></sec></article>"""
        )
        review = ET.fromstring(
            """<article><table-wrap id="T2"><tr><td><xref rid="r" ref-type="bibr">66</xref></td><td>SD rats</td><td>25 (5/Gs)</td></tr></table-wrap><ref id="r"><pub-id pub-id-type="pmid">32054526</pub-id></ref></article>"""
        )
        x = extract(primary, review, "r")
        self.assertEqual(x, Allocation(32054526, 36185607, 20, (5,) * 5, 25))
        self.assertIn("20 < 25", x.lean())
        with self.assertRaises(ValueError):
            extract(primary, review, "z")
        review.findall(".//td")[2].text = "25 (4/Gs)"
        with self.assertRaises(ValueError):
            extract(primary, review, "r")
        with self.assertRaises(ValueError):
            Allocation(1, 2, 3, ("1] --",), 4).lean()

    def test_extension_masks(self):
        for m in range(64):
            if m in {
                0,
                1,
                2,
                3,
                6,
                7,
                10,
                11,
                14,
                15,
                18,
                19,
                22,
                23,
                26,
                27,
                30,
                31,
                50,
                54,
                58,
                62,
            }:
                self.assertEqual(
                    decode(encode({1: [2]}, {(1, 2): m}))[1].get((1, 2), 0), m
                )
            else:
                with self.assertRaises(ValueError):
                    encode({1: [2]}, {(1, 2): m})
        for b in [b"LSC1\x80\x00", b"LSC1\x01\x01\x01\x00", b"LSC1\x80" * 6]:
            with self.assertRaises(ValueError):
                decode(b)


class CompilationTests(unittest.TestCase):
    def test_notice_and_table(self):
        import gzip
        import json
        from hashlib import sha256
        from pathlib import Path
        from tempfile import TemporaryDirectory

        from evaluation.lean_science import compile_graph
        from evaluation.verify_science import expansion, repeated, table_notices

        with TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "jats").mkdir()
            snapshot = d / "catalogue"
            snapshot.write_bytes(
                b'const R=[{"s":"dupes","id":"a","p":[{"id":"PMC1","m":"1","d":"10.1/a"},{"id":"PMC2","m":"2","d":"10.1/b"}]}]'
            )
            graph = b'{"1":[8,9],"2":[8,9]}'
            (d / "graph.json").write_bytes(graph)
            report = {
                "snapshot": sha256(snapshot.read_bytes()).hexdigest(),
                "links_sha256": sha256(graph).hexdigest(),
                "citations": 4,
                "citing": 2,
                "candidates": {},
            }
            for k in (8, 9):
                article = f"""<article xmlns:xlink="http://www.w3.org/1999/xlink"><front><article-meta>
                <article-id pub-id-type="pmc">PMC{k}</article-id><article-id pub-id-type="pmid">{k}</article-id>
                </article-meta></front><body><table-wrap><table><tr><td><xref rid="r" ref-type="bibr">3</xref></td></tr></table></table-wrap></body>
                <back><ref-list><ref id="r"><pub-id pub-id-type="pmid">3</pub-id><related-article related-article-type="retraction-forward" xlink:href="PMC4"/></ref></ref-list></back></article>""".encode()
                (d / "jats" / f"{k}.xml.gz").write_bytes(gzip.compress(article))
                report["candidates"][str(k)] = {
                    "seeds": [1, 2],
                    "confirmed": [1],
                    "pmc": f"PMC{k}",
                    "acquisition": {
                        "status": "matched",
                        "sha256": sha256(article).hexdigest(),
                    },
                }
            (d / "forward.json").write_text(json.dumps(report))
            stats = compile_graph(snapshot, d)
            self.assertEqual(stats["bits"], [2, 2, 2, 0, 2, 2])
            data = (d / "science.lsc").read_bytes()
            side = json.loads(gzip.decompress((d / "receipts.json.gz").read_bytes()))
            rows = table_notices(data, side)
            self.assertEqual(rows, [(3, 8, 4), (3, 9, 4)])
            self.assertEqual(len(list(repeated(rows))), 1)
            self.assertEqual(list(expansion(data))[-1], "3 9 54\n")
            side["receipts"]["3/8"][2] = []
            with self.assertRaises(ValueError):
                table_notices(data, side)
            (d / "jats" / "9.xml.gz").write_bytes(gzip.compress(b"<article/>"))
            with self.assertRaises(ValueError):
                compile_graph(snapshot, d)


class ReaderTests(unittest.TestCase):
    def test_lean_reader_parity(self):
        import shutil
        import subprocess
        from pathlib import Path
        from tempfile import TemporaryDirectory

        from evaluation.verify_science import ROOT, expansion

        if not shutil.which("lean"):
            self.skipTest("Lean unavailable")
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "batch.lsc"
            good = encode(
                {1: [2, 3, MAX_ID], 5: [], MAX_ID: [1]}, {(1, 2): 7, (1, MAX_ID): 54}
            )
            for blob in [good, good[:-1], b"LSC1\x01\x01\x01\x84\x01"]:
                path.write_bytes(blob)
                proc = subprocess.run(
                    ["lean", "--run", "lean/LeanScience.lean", path, "--dump"],
                    check=False,
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                    timeout=90,
                )
                if blob == good:
                    self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
                    self.assertEqual(proc.stdout, "".join(expansion(blob)))
                else:
                    with self.assertRaises(ValueError):
                        decode(blob)
                    self.assertNotEqual(proc.returncode, 0)
                    self.assertRegex(proc.stderr, "invalid edge|truncated integer")
