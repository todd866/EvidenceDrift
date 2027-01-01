"""Small HMM solved by an independent unscaled recursion."""
import numpy as np


def validate(params,decode):
    # Reuse the compiled kernels in the replay process.
    Q,pi,E,w = params
    np.testing.assert_allclose(Q.sum(axis=1),1)
    np.testing.assert_allclose(pi@Q,pi,atol=1e-12)
    np.testing.assert_allclose(w,np.r_[np.ones(13),np.tile([1,0],8),np.tile([1,0,.5],11)])
    for seq in (np.zeros(60,dtype=int),np.arange(60)%3):
        expect = []
        for pos in range(0,len(seq),10):
            f = pi*E[:,seq[0]]
            for v in seq[1:pos+1]:
                f = (f@Q)*E[:,v]
            b = np.ones(len(pi))
            for v in seq[pos+1:][::-1]:
                b = Q@(E[:,v]*b)
            expect.append(((f*b)@w)/(f@b))
        np.testing.assert_allclose(decode(seq,params),expect,atol=1e-12,rtol=1e-10)
    # Independent state groups induced by equal emission rates.
    ids = np.repeat(np.arange(32),[1]*13+[2]*8+[3]*11)
    assert np.all(np.diff(E[np.unique(ids,return_index=True)[1],0])<0)
    for i in range(32):
        assert np.all(E[ids==i]==E[ids==i][0])
