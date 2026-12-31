import itertools
import unittest
from cap_screen import interval,screen,ET
from uir import estimates,reconcile,variance_limits


class Cells(unittest.TestCase):
    def test_exhaustive(self):
        for n in range(1,26):
            for c in range(n+2):
                for pct in ('0','1.0','12.5','33.3','50','75.00','99','100'):
                    for slack in (1,2):
                        den=10**len(pct.partition('.')[2])
                        v=int(pct.replace('.',''))
                        ok=[d for d in range(max(c,1),n+1) if
                            abs(200*c*den-2*v*d)<=slack*d]
                        self.assertEqual(interval(c,pct,n,slack),(ok[0],ok[-1]) if ok else None)

    def test_table(self):
        table='<table-wrap><tr><th>A</th><th>B (N=10)</th></tr>'
        table+=''.join(f'<tr><td>X</td><td>{v}</td></tr>' for v in
                       ['1 (10%)','2 (20%)','3 (30%)','4 (33%)','3 (50%)'])
        root=ET.fromstring('<root>'+table+'</table-wrap></root>')
        self.assertEqual([r[8] for r in screen(root)],['fixed']*3+['outside','smaller'])

    def test_retained(self):
        caps=(7,6,5,4)
        allcells=list(itertools.product(*(range(1,x+1) for x in caps)))
        for row in allcells[::31]:
            target=tuple(round(v,3) for v in estimates(row)[:3])
            valid=[r for r in allcells if all(abs(x-y)<=.0005000001
                   for x,y in zip(estimates(r)[:3],target))]
            self.assertEqual(sum(reconcile(caps,target)),max(map(sum,valid)))

    def test_vasopressor(self):
        target=(1.612,1.160,2.241)
        for caps in [(180,32,2449,2868),(180,44,2449,2856)]:
            self.assertIsNone(reconcile(caps,target))
            lower,upper=variance_limits(caps,target)
            self.assertGreater(lower,upper)
            self.assertLess(upper,28277/1000000)
