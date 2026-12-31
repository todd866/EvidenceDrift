import unittest
from arm_screen import screen


def example(abstract,span=''):
    cells=''.join(f'<tr><td>{i}</td><td>{n}</td><td>1000</td><td>2000</td></tr>'
                  for i,n in enumerate((3000,3000,3001)))
    return f"""<article><front><article-meta><abstract>{abstract}</abstract></article-meta></front>
    <body><table-wrap><table><thead><tr><th {span}>Author</th><th>Sample size</th>
    <th>A</th><th>B</th></tr></thead><tbody>{cells}</tbody></table></table-wrap></body></article>"""


class Screen(unittest.TestCase):
    def test_counts(self):
        rows=list(screen(example('9 001 participants')))
        self.assertEqual(rows[0][-2:],(9001,9001))
        self.assertEqual(rows[-1][-3:],(3,3001,3000))
        self.assertEqual(len(rows),4)

    def test_abstain(self):
        self.assertFalse(list(screen(example('9001 participants','rowspan="2"'))))
        rows=list(screen(example('7212 oocyte donation cycles and 162 082 cycles')))
        self.assertEqual({r[1] for r in rows},{'row'})
