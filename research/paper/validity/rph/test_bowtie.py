from unittest import TestCase
from itertools import product
from bowtie import INPUTS, observe, stages, solve, FIELDS, TARGETS, CHART
from disclosure import best_bits, sign_bits, rank, splits, Interval
from one_bit import age_panel, imaging, AGE, CALL, DEAD_CALLED
from rescan import Screen


def scenarios():
    for bits in product((0,1),repeat=len(INPUTS)):
        p=dict(zip(INPUTS,bits))
        c,v,e,i,a,h,f,r,o,l,d=bits
        def harm(scan,transfer):
            return int(o or (c and r and not f and not (transfer and (v*e or scan*a))))
        recognised=int(c and h and (v*e or i*a))
        p.update(missed=c-recognised,chartRecognition=d*recognised,
                 chartOutcome=l*harm(i,h),adverse=harm(i,h),pathway=(c-recognised)*(1-f)*r,
                 scanBenefit=harm(i,h)-harm(1,h),transferBenefit=harm(i,h)-harm(i,1))
        p.update(observe(p))
        yield p


class BowtieTest(TestCase):
    def test_all_levels(self):
        rows=list(scenarios())
        for (name,block),sizes in zip(stages(rows),[
                [0,0,0,0,0],[0,0,0,None,2],[1,1,1,None,3],
                [2,3,1,None,4],[2,None,1,None,4]],strict=True):
            for t,n in zip(TARGETS,sizes,strict=True):
                sets,w=solve(block,t)
                if n is None:
                    a,b=(block[i] for i in w)
                    self.assertTrue(all(a[k]==b[k] for k in CHART+FIELDS))
                    self.assertNotEqual(a[t],b[t])
                else:
                    self.assertEqual(len(sets[0]),n)
                    for subset in sets:
                        pairs={(tuple(p[k] for k in CHART+subset),p[t]) for p in block}
                        self.assertEqual(len(pairs),len({x for x,_ in pairs}))
        self.assertEqual(solve(rows,'missed')[0],[('reference','transfer')])

    def test_bits(self):
        data=imaging(Screen(62,56,3),Screen(83,46,4),True)
        self.assertEqual(best_bits(data)[0][0],('after',2))
        self.assertEqual(sign_bits(data),[('after',1)])
        self.assertEqual(splits({1:Interval(0,1)}),{})
        for weights,band in [(AGE,'75–84'),(CALL,'65–74'),
                            (tuple(a-b for a,b in zip(AGE,CALL)),'85+')]:
            answers=age_panel(CALL,DEAD_CALLED,weights)
            self.assertEqual(rank(answers)[0][0],band)
            self.assertEqual(best_bits(answers)[0][0][0],band)
