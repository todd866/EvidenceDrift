"""Cross-check every exported Lean path when a worker replay is requested."""
from unittest import TestCase, skipUnless
import os
from bowtie import load, INPUTS
from test_bowtie import scenarios


class Export(TestCase):
    @skipUnless(os.getenv('BOWTIE_ROWS'),'requires Lean scenario export')
    def test_lean_paths(self):
        rows=load(os.environ['BOWTIE_ROWS'])
        index={tuple(p[k] for k in INPUTS):p for p in rows}
        for p in scenarios():
            self.assertEqual(index[tuple(p[k] for k in INPUTS)],p)
