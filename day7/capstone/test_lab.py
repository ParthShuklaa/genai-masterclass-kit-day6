from app import *
import unittest
class Lab(unittest.TestCase):
    def test_domains(self):
        self.assertEqual(len(cases),6)
        for name,c in cases.items():
            with self.subTest(name=name):
                self.assertTrue(all(x['passed'] for x in evaluate(c,c['concepts'])))
                q=c['questions'][1]['query']
                n=c['limit']
                for v in [None,-1,n-1,n,n+1]:
                    r=answer(c,q,v)
                    if v is None or v<0:
                        self.assertNotIn('draft',r)
                    else:
                        self.assertEqual(r['decision'],c['high'] if v>n else c['low'])
                        self.assertIn('SIMULATED',simulate(r,'approve'))
                        for choice in ['timeout','pending','reject','unexpected']:
                            self.assertNotIn('SIMULATED',simulate(r,choice))
                self.assertNotIn('draft',answer(c,'lunar eclipse',n))
                self.assertIn('5/5',page(dict(domain=name,value=str(n))))
    def test_copay(self):
        self.assertEqual(answer(cases['insurance'],'cost share',150000)['illustrative_copay_INR'],15000)
