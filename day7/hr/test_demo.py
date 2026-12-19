import unittest
from demo import *
class Lab(unittest.TestCase):
    def test_sweep(self):
        for a,score in [(0,.29684),(.5,.14842),(.8,None),(1,None)]:
            hits=retrieve(question,docs,glossary,a)
            self.assertEqual(hits[0]['score'] if hits else None,score)
    def test_cases(self):
        self.assertTrue(all(x['passed'] for x in evaluate(case,glossary)))
    def test_limit(self):
        self.assertEqual(policy(2000),case['low'])
        self.assertEqual(policy(2001),case['high'])
    def test_expansion(self):
        self.assertFalse(retrieve('souvenir',docs,glossary))
        self.assertEqual(retrieve('souvenir',docs,{'topic':['gift','present','souvenir']})[0]['id'],'HR-1')

if __name__ == "__main__":
    unittest.main()
