import unittest
import numpy as np
from scipy.stats import chi2_contingency
from statsmodels.genmod.cov_struct import Independence,OrdinalIndependence
from statsmodels.genmod.generalized_estimating_equations import OrdinalGEE,GEE
from statsmodels.genmod.families import Poisson
from ivf_joint import A,B,build,counts,expand,check_pair,search
from ivf_ordinal import GRADES,COUNTS,evaluator,report

EXAMPLES=[((1,1,0),(0,18,3)),((0,7,0),(7,29,5))]


def matrix(histograms):
    rows=[]
    group=0
    for arm,hist in enumerate(histograms):
        for sequence,k in hist.items():
            for _ in range(k):
                group+=1
                rows.extend((group,arm,GRADES.index(c)) for c in sequence if c!='?')
    return np.array(rows).T


class Joint(unittest.TestCase):
    def test_enumeration(self):
        self.assertEqual([len(list(expand(a))) for a in (A,B)],[109,3276])
        cached={}
        for idx,arm in enumerate((A,B)):
            for key,vm,va in expand(arm):
                h=build(arm,key)
                self.assertEqual(tuple(sum(v for s,v in h.items() if len(s)>=i)
                    for i in range(1,len(arm[0])+1)),arm[0])
                self.assertEqual([sum(v for s,v in h.items() if s[0]==g) for g in 'mts'],
                                 [[8,0,4],[29,7,3]][idx])
                self.assertEqual([sum(v*s.count(g) for s,v in h.items()) for g in GRADES],
                                 list(COUNTS[idx]))
                n,e,d,z=counts(h,'mts')
                self.assertEqual(d,e-key[0]-key[2])
                self.assertAlmostEqual(va,z)
                self.assertAlmostEqual(vm,counts(h,'m')[3])
                self.assertEqual(counts(h,'t')[2],COUNTS[idx][2])
                self.assertEqual(counts(h,'s')[2],COUNTS[idx][3])
                cached[idx,key]=h
        valid=list(search())
        self.assertEqual(len(valid),15247)
        self.assertEqual(sum(not a[2] and not b[2] for a,b,*_ in valid),876)
        for a,b,x,y,pm,pa in valid:
            self.assertEqual([round(p,3) for p in check_pair(cached[0,a],cached[1,b])],
                             [.001,.008,.001,.712])

    def test_external(self):
        for a,b in EXAMPLES:
            hs=[build(A,a),build(B,b)]
            group,arm,y=matrix(hs)
            ps=check_pair(*hs)
            for i,outcome in [(0,y>0),(1,y==1),(3,y==3)]:
                # Poisson and log-binomial GEE have identical fits and robust
                # sandwich in this saturated two-group independence design.
                fit=GEE(outcome.astype(float),np.column_stack([np.ones(len(arm)),arm]),
                        group,family=Poisson()).fit()
                self.assertAlmostEqual(np.asarray(fit.pvalues)[-1],ps[i],places=7)
            self.assertAlmostEqual(chi2_contingency([[0,456],[11,463]],correction=False).pvalue,ps[2])
            for diag,cov in [(False,OrdinalIndependence()),(True,Independence())]:
                fit=OrdinalGEE(y,arm[:,None],group,cov_struct=cov).fit()
                self.assertTrue(fit.converged)
                self.assertAlmostEqual(np.asarray(fit.pvalues)[-1],evaluator(diag)(a,b),places=7)

    def test_joint(self):
        rows=list(report())
        self.assertEqual(len(rows),41)
        self.assertEqual(sum(r[3] for r in rows),15201)
        self.assertEqual(sum(r[4] for r in rows),0)
