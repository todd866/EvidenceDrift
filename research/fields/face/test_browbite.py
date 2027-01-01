import os
import sys
import unittest
from pathlib import Path

from browbite import compare, models, validation

folder = Path(os.environ.get("BROWBITE_DATA", "."))


class Sites(unittest.TestCase):
    def test_strict(self):
        self.assertEqual(compare([2, 4, 1, 4, 8] + [6] * 9), (1, 4 / 6, 10))

    def test_scaling(self):
        v = [1, 3, 2, 6, 9] + [4] * 9
        self.assertEqual(compare(v), compare([5 * x for x in v]))

    @unittest.skipUnless(
        (folder / "s3").exists() or __name__ == "__main__", "use replay for sources"
    )
    def test_grid(self):
        for name in ["s3", "s4"]:
            data = models(folder / name)
            for x in data.values():
                self.assertEqual(len(x), 14)
                self.assertGreater(min(r[2] for r in x), 0)
            self.assertEqual(
                set(data), {"GRGL", "BERG", "KSAN1", "KSAN2", "MALP", "TIGA", "WAFR"}
            )
        self.assertEqual(models(folder / "s3")["GRGL"][0], (27, 61, 79))
        self.assertEqual(models(folder / "s4")["GRGL"][0], (19, 43, 58))

    @unittest.skipUnless(
        (folder / "led").exists() or __name__ == "__main__", "use replay for sources"
    )
    def test_validation(self):
        bench, sim = validation(folder / "led")
        self.assertEqual(bench[2], (3.33, 5))
        self.assertEqual(sim[2], (6, 7))
        self.assertEqual(bench[4], (15, 14.67))


if __name__ == "__main__":
    folder = Path(sys.argv.pop())
    unittest.main()
