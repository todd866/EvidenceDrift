from unittest import TestCase
from bajolinks import matrix,gaps,D,K,C

class Links(TestCase):
    def test_triangle(self):
        names=[D,K,C]+[str(i) for i in range(24)]
        tokens=names.copy()
        for i,x in enumerate(names):
            tokens.extend([x]+['0.011']*i+['0'])
        m=matrix(tokens)
        self.assertEqual(len(m),27)
        self.assertEqual((m[D][K],m[K][D],m[K][K]),(11,11,0))
        with self.assertRaises(AssertionError):
            matrix(tokens+['0'])
        with self.assertRaises(AssertionError):
            matrix(tokens[:-1]+['0.001'])

    def test_distances(self):
        for a,b,c in [(21,10,7),(9,2,1),(20,12,9),(16,4,8)]:
            m={D:{K:25,C:14,'r':b},K:{C:22,'r':a},C:{'r':c}}
            dc=14-b-c
            self.assertEqual(gaps(m,'r'),(dc-(22-a-c),dc-(25-a-b)))
