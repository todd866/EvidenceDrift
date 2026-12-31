from unittest import TestCase
from outcome_link import RCT, OTHER, Signature, Block, reconstruct, candidates


class TestOutcome(TestCase):
    def test_fig5(self):
        self.assertEqual(reconstruct(RCT+OTHER),Signature(6,367,407,2.45,1.05,5.73,.04,45))
        self.assertEqual(reconstruct(RCT),Signature(3,249,253,2.90,.97,8.68,.06,63))
        self.assertEqual(reconstruct(OTHER),Signature(3,118,154,1.62,.37,7.04,.52,20))

    def test_ambiguity(self):
        target=reconstruct(RCT)
        blocks=[Block(x,'Overall',502,(49,16),target) for x in ('A','B')]
        self.assertEqual(candidates(blocks,target),blocks)
        self.assertEqual(candidates(blocks,reconstruct(OTHER)),[])

    def test_single_zero(self):
        self.assertEqual(reconstruct(OTHER).n,118)
        for x in [(1,0,4,7),(0,4,0,7),(4,4,7,7)]:
            with self.assertRaises(ValueError):
                reconstruct([x,*RCT])


class TestBatches(TestCase):
    def test_key_alignment(self):
        from panel_audit import verify
        groups={'a':['x','y'],'b':['z']}
        self.assertEqual(verify(groups,{'b':[{'id':'z'}]}),([{'id':'z'}],['x','y']))
        for ids in (['x','x'],['x','z'],['x']):
            with self.assertRaises(ValueError):
                verify(groups,{'a':[{'id':i} for i in ids]})
        with self.assertRaises(ValueError):
            verify({'a':['x','y'],'b':['y']},{})
