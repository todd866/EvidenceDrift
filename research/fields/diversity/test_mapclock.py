import unittest
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import lomax, gamma
from scipy.integrate import quad
from mapclock import simulate, normalized, fit, CUT, SHAPES


class MapChecks(unittest.TestCase):
    def test_scale_and_inverse(self):
        bp = np.array([0.,1.,2.,3.])
        a = [(bp,np.array([0.,.1,.1,.7]))]
        b = [(bp,2*a[0][1])]
        for measured,factor in [(b,2),(normalized(a,b),1)]:
            true,obs = simulate(a,measured,np.random.default_rng(42),4000).T
            np.testing.assert_allclose(obs,factor*true,atol=1e-14)

    def test_truncation(self):
        for k,t in [(2.4,79),(2.9,81)]:
            ages = gamma(k+1,scale=t/k)
            def survive(x):
                return quad(lambda a: np.exp(-x*a)*ages.pdf(a),0,np.inf)[0]
            for x in (.003,.01,.05):
                self.assertAlmostEqual(survive(x+CUT)/survive(CUT),
                                       lomax.sf(x,k+1,scale=k/t+CUT),places=9)

    def test_profile(self):
        rng = np.random.default_rng(1907)
        for x in [rng.exponential(.0125,240),rng.pareto(3.4,240)*.032]:
            def objective(log_t):
                scale = k/np.exp(log_t)
                return -(lomax.logpdf(x+CUT,k+1,scale=scale).sum()
                         - len(x)*lomax.logsf(CUT,k+1,scale=scale))
            null = -len(x)*(1+np.log(x.mean()))
            best = null
            for k in SHAPES:
                opt = minimize_scalar(objective,bounds=(1,7),method='bounded')
                best = max(best,-opt.fun)
            gain,_,_ = fit(x[None,:])
            self.assertAlmostEqual(best-null,gain[0],places=6)
