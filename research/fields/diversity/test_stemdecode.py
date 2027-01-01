"""Independent marginal ancestry expectations and genealogy checks."""
import msprime as ms
import numpy as np


def check(g,branch,data,occ):
    d = ms.Demography.from_demes(g)
    ages = np.array([0,560000,700000,1000000])/29
    p = d.debug().lineage_probabilities(ages)[1:,d[branch].id,:]
    first = d['stem1'].id
    np.testing.assert_allclose(p[:,first]+p[:,d['stem2'].id],1,atol=1e-6)
    # Symmetric migration from 560 ka onwards gives exponential relaxation.
    m = next(z.rate for z in g.migrations if z.source=='stem1' and z.dest=='stem2')
    predicted = .5+(p[0,first]-.5)*np.exp(-2*m*(ages[1:]-ages[1]))
    np.testing.assert_allclose(p[:,first],predicted,atol=1e-6)
    if np.any((occ<0)|(occ>1)):
        raise ValueError('occupancy')
    # Loose implementation check only. Windows within a block share histories.
    np.testing.assert_allclose(occ.mean(axis=0),predicted,atol=.1)
    t = np.sort(data,axis=2)
    np.testing.assert_array_equal(t[:,:,1],t[:,:,2])
    if data[:,:,1:].min()<2500:
        raise ValueError('archaic age')
    print('marginal expectation',*(f'{v:.4f}' for v in predicted))
