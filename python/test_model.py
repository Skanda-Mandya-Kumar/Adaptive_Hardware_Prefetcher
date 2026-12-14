import unittest
from cache import Cache
from predictor import Stride
from memory import Memory
from simulator import simulate
from workloads import generate
class Model(unittest.TestCase):
    def test_cache(self):
        c=Cache(1,2);c.fill(1);c.fill(2,True);self.assertEqual(c.fill(3),(2,True))
    def test_stride(self):
        p=Stride();p.observe(4,8);p.observe(4,6);self.assertEqual(p.observe(4,4),[2,0])
    def test_memory(self):
        m=Memory(10,2,2,1);self.assertEqual(m.request(1,0,True),12);self.assertIsNone(m.request(2,0,True));self.assertEqual(m.request(2,0,False),14)
    def test_demand(self):
        s=simulate([(0,4,0),(1,4,0)],"none");self.assertEqual((s["hits"],s["misses"],s["cycles"]),(1,1,84))
    def test_invariants(self):
        for kind in ("sequential","reverse","stride","mixed","random","streams"):
            for mode in ("none","next","stride","adaptive"):
                s=simulate(generate(kind,300),mode);self.assertEqual(s["hits"]+s["misses"],300);self.assertLessEqual(s["useful"]+s["late"]+s["unused"],s["issued"])
