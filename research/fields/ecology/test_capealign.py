import os
from unittest import TestCase
from capealign import bridge, np, Path, rasterio


class Align(TestCase):
    def test_profiles(self):
        z = np.array([4.,2.,1.,-7.,-21.,-26.])[:,None]
        wet = np.array([0.,0.,1.,1.,1.,1.])[:,None]
        for p in (.5,1,2):
            out = bridge(z,wet,20,p)
            np.testing.assert_allclose(out[:2],z[:2])
            np.testing.assert_allclose(out[4:],z[4:])
            np.testing.assert_allclose(out[2:4,0],-21*np.array([.2,.6])**p)

    def test_source_registration(self):
        root = Path(os.environ['CAPE_DATA'])
        with rasterio.open(root/'sid.tif') as ids, rasterio.open(root/'world.tif') as w, \
             rasterio.open(root/'cop.tif') as cop:
            np.testing.assert_allclose(ids.xy(960,2208),(24.2+1/480,-34-1/480))
            np.testing.assert_allclose(w.xy(12000,2400),(24.2+1/24000,-34-1/24000))
            np.testing.assert_allclose(cop.xy(0,720),(24.2,-34))
            self.assertEqual(ids.read(1,window=((987,988),(2253,2254))).item(),1)

    def test_baselines(self):
        rows = [line.split() for line in Path(__file__).with_name('capealign.txt')
                .read_text().splitlines() if line[0].isdigit() and not line.startswith('2021')]
        self.assertEqual(len(rows),70)
        for a,p,t,h,d,e,n,f in rows:
            self.assertEqual(int(n)==0,float(f)==-1)
            if int(t)==0 and int(a):
                self.assertLess(float(e),.06)
                self.assertLess(float(f),2)
            if a in ('20','40') and h=='-44.48':
                self.assertEqual(float(f),100)
                self.assertEqual(int(n),1024)
