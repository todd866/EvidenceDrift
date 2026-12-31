from domains import classify,ratio,headings
import unittest

class TestDomain(unittest.TestCase):
    def test_bound(self):
        a={'links':{'title':[],'si':['y','x'],'abstract':['x']},'tags':['Randomized Controlled Trial']}
        b={'links':{'title':[],'si':[],'abstract':['z']},'tags':['Journal Article']}
        h=classify({'1':a,'2':b})
        self.assertEqual(h['x'],[{'1'},{'1'},{'1'}])
        self.assertEqual(h['y'],[{'1'},set(),set()])
        self.assertEqual(h['z'],[{'2'},{'2'},set()])
    def test_ratio(self):
        years={'1':['a','b'],'2':['c','d']}
        n={'1':2,'2':2}
        self.assertEqual(ratio(years,n,{'a','c'},{'b','c'}),'50.0/50.0/50.0')
        self.assertEqual(ratio(years,n,set(),{'a'}),'empty')
    def test_heading(self):
        self.assertEqual(headings({}),set())
        x={'derivedSection':{'conditionBrowseModule':{'meshes':[{'term':'a'}],'ancestors':[{'term':'a'},{'term':'b'}]}}}
        self.assertEqual(headings(x),{'a','b'})
